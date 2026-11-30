from pydantic import BaseModel, EmailStr, Field, ConfigDict

#what the user sends
class CreateRequest(BaseModel):
  name: str = Field(min_length=3 ,max_length=100)
  email: EmailStr 
  subject: str= Field(min_length=7, max_length=200)
  message: str = Field(min_length=10, max_length=300)
  
  
  # what the backend will send
class RequestResponse(BaseModel):
  id: int
  name: str
  email: EmailStr
  subject: str
  message: str
  
model_config = ConfigDict(from_attributes=True)
  
  