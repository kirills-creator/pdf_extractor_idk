from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class ResponseType(BaseModel):
    education: Optional[str] = Field(default = None, max_length=600)
    skills: Optional[str] = Field(default = None, max_length = 400)
    experience: Optional[list[str]] = Field(default = None, max_length=300)
    wanted_position: Optional[str] = Field(default = None, max_length=100)
    special: Optional[str] = Field(default = None, max_length=300)





# добавить нормальную проверку номера телефона




