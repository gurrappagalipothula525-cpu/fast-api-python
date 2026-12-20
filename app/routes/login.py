# from bson import ObjectId
from fastapi import APIRouter, HTTPException
from app.models.login  import Login
from app.config.db import conn
from app.schemas.login import loginEntity
from bson import ObjectId
from bson.errors import InvalidId
Login=APIRouter()


@Login.get("/login")
async def loginUser(loginUser:Login):
    print(loginUser)
    print(usersEntity(conn.usersdb.users.find()))
    return usersEntity(conn.usersdb.users.find()) 

@Login.get("/logout")
async def logoutUser():
   
    print(usersEntity(conn.usersdb.users.find()))
    return usersEntity(conn.usersdb.users.find()) 

