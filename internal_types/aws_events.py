from pydantic import BaseModel, EmailStr
from enum import Enum

class UserPoolTriggerSourceEnum(str, Enum):
    confirmUser = "PostConfirmation_ConfirmSignUp"

class RequestAttributes(BaseModel):
    name: str
    email: EmailStr

class PostConfirmationEvent(BaseModel):
    version: str
    triggerSource: UserPoolTriggerSourceEnum
    region: str
    userPoolId: str
    userName: str
    callerContext: str
    request: RequestAttributes
    response: dict
