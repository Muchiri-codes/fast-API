from fastapi import APIRouter, status, Depends, HTTPException
from app.models.send_requests import CreateRequest, RequestResponse
from app.database.connection import get_db
from sqlalchemy.orm import Session
from app.models.requests import Requests
from sqlalchemy.exc import IntegrityError

router = APIRouter(
  prefix="/api/v1/requests",
  tags=["routers"]
) 

@router.post("/", response_model= RequestResponse, status_code=status.HTTP_201_CREATED)
def create_request(
  user_input: CreateRequest,
  db: Session= Depends(get_db)
):
  new_request = Requests(
    name = user_input.name,
    email = user_input.email,
    subject = user_input.subject,
    message = user_input.message,
  )
  
  
  try:
   db.add(new_request)
   db.commit()
   db.refresh(new_request)
  
  except IntegrityError:
   db.rollback()
   raise HTTPException(
    status_code=status.HTTP_409_CONFLICT,detail="Seems you resent the same message"
  )
  
  return new_request