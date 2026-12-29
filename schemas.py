from pydantic import BaseModel,EmailStr,Field,ConfigDict
from datetime import datetime , timezone


class postbase(BaseModel):
    content:str = Field(min_length=1)
    title:str = Field(min_length=1,max_length=100)


class postresponse(postbase):
    model_config=ConfigDict(from_attributes=True)

    user_id:int
    time_posted:datetime
