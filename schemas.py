from pydantic import BaseModel,EmailStr,Field,ConfigDict
from datetime import datetime 
class postbase(BaseModel):
    content:str 
    title:str 
class postcreate(BaseModel):
    content:str 
    title:str 
    time_posted:datetime = Field(default_factory=datetime.now)


class postresponse(postbase):
    model_config=ConfigDict(from_attributes=True)

    user_id:int
    time_posted:datetime

class userbase(BaseModel):
    username:str = Field(min_length=1,max_length=30)

class userpublic(userbase):
    id:int

class usercreate(userbase):
    email:EmailStr
    passwords:str = Field(min_length=8)

class userprivate(userpublic):
    email:EmailStr

class Token():
    acess_token:str
    token_type:str
