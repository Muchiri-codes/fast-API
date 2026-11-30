from app.database.connection import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer
from pydantic import EmailStr

class Requests(Base):
  __tablename__ = "requests"
  id:Mapped[int] = mapped_column(
    Integer,
    primary_key=True,
    index=True,
    unique=True,
  )
  
  name:Mapped[str] = mapped_column(
    String(255),
    nullable=False,
    index=True
  )
  
  email:Mapped[str] = mapped_column(
    String(255),
    nullable=True
  )
  subject: Mapped[str] = mapped_column(
    String(255),
    nullable=True,
    index= False
  )
  message:Mapped[str] = mapped_column(
    String(255),
    nullable= True
  )