from pydantic import EmailStr, BaseModel


class RandomUser(BaseModel):
    name: str
    email: EmailStr
    password: str
