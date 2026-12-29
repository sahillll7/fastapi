from __future__ import annotations

from sqlalchemy import ForeignKey, Integer, String , DateTime , Text
from sqlalchemy.orm import  Mapped, mapped_column, relationship
from datetime import datetime , timezone

from database import base

class post(base):
    __tablename__ = 'posts'

    id : Mapped[int] = mapped_column(Integer , primary_key=True,index=True)
    title : Mapped[str]= mapped_column(String(100) , nullable=False)
    content : Mapped[str]= mapped_column(Text , nullable=True)
    user_id : Mapped[int]= mapped_column(Integer , ForeignKey('users.id') )
    time_posted : Mapped[datetime]=mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.UTC)) 

    author1:Mapped['user']=relationship(back_populates='posts1')


   
class user(base):
    __tablename__ = 'users'

    id : Mapped[int] = mapped_column(Integer , primary_key=True,index=True)
    user_name : Mapped[str]= mapped_column(String , unique=True, nullable=False)
    email : Mapped[str]= mapped_column(String , unique=True , nullable=False)



    posts1:Mapped[list['post']]=relationship(back_populates='author1')