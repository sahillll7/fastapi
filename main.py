from fastapi import FastAPI , HTTPException , Depends  ,status 
from schemas import postcreate, postresponse 
from sqlalchemy import select
from typing import Annotated
from database import get_db , AsyncSession , base ,engine
import models
from fastapi.templating import Jinja2Templates
from contextlib import asynccontextmanager


@asynccontextmanager
async def Lifespan(_s:FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(base.metadata.create_all)

    yield
    await engine.dispose()



app=FastAPI(lifespan=Lifespan)

templates = Jinja2Templates(directory='templates')




@app.get('/',name='home')
@app.get('/posts',response_model=list[postresponse],name='posts')
async def get_posts(db:Annotated[AsyncSession,Depends(get_db)]):
    result= await db.execute(
        select(models.post)
    )
    posts_view = result.scalars().all()

    return posts_view


@app.get('/{post_id}/{user_name}',response_model=postresponse,name='get_post')
async def get_post(post_id:int,_user_name:str,db:Annotated[AsyncSession,Depends(get_db)]):
    result= await db.execute(
        select(models.post).where(models.post.id==post_id)
    )

    post_present=result.scalars().first()

    if not post_present:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='unable to find post'
        )
    else:
        return post_present



@app.post('/posts',response_model=postcreate,name='create_post',status_code=status.HTTP_201_CREATED)
async def create_post(post:postcreate,db:Annotated[AsyncSession,Depends(get_db)]):
    new_post=models.post(
        title=post.title,
        content=post.content,
        time_posted=post.time_posted
        )

    db.add(new_post)
    await db.commit()
    await db.refresh(new_post,attribute_names=['author'])
    return new_post




@app.delete('/{post_id}/delete/',status_code=status.HTTP_204_NO_CONTENT,name='post_delete')
async def del_post(post_id:int,db:Annotated[AsyncSession,Depends(get_db)]):
    result= await db.execute(
        select(models.post).where(models.post.id==post_id)
    )
    post_present=result.scalars().first()

    if not post_present:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='post does not exist'
        )
    else:
        await db.delete(post_present)
        await db.commit()
        await db.refresh()