from fastapi import APIRouter
from pydantic import EmailStr

router = APIRouter(
  prefix="/users"
)

@router.get("/", tags=["users"])
async def fetch_users():
  return [{"username": "Rick"}, {"username": "Morty"}]


@router.get("/me", tags =["users"])
async def read_users_me():
  return {"username":"john Muchiri"}


@router.get("/{username}", tags=["list"])
async def read_users(username:str):
  return {"username": username}


@router.post("/people", tags = ["people"])
def add_people(username: str, email: EmailStr):
  return{
    "username":username,
    "email": email
  }
