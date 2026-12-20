# from bson import ObjectId
from fastapi import APIRouter, HTTPException
from app.models.departments  import Departments
from app.config.db import conn
from app.schemas.departmetnts import department_entity, departments_entity
from bson import ObjectId
from bson.errors import InvalidId
departments=APIRouter()


@departments.get("/departments")
async def get_all_department():
   
    print(departments_entity(conn.usersdb.Departments.find()))
    return departments_entity(conn.usersdb.Departments.find()) 


@departments.get("/departments/{id}")
async def get_departments(id):
    try:
        obj_id = ObjectId(id)
    except InvalidId:
        raise HTTPException(status_code=400, detail="Invalid user ID")

    departments = conn.usersdb.Departments.find_one({"_id": obj_id})

    if not departments:
        raise HTTPException(status_code=404, detail="User not found")
    
    departments["department_id"] = str(departments["_id"])
    print(departments)
    return departments

@departments.post("/departments")
async def create_department(departments:Departments): # pyright: ignore[reportInvalidTypeForm]
    # conn.local.insert_one(user)
    print("user created ==> "+departments)

    conn.usersdb.Departments.insert_one(dict(departments))

    return departments_entity(conn.usersdb.Departments.find()) 


@departments.post("/departments/{id}")
async def update_department(id,departments:Departments): # pyright: ignore[reportInvalidTypeForm]
    conn.usersdb.Departments.find_one_and_update({"_id":ObjectId(id)},{"$set":dict(user)})

    return departments_entity(conn.usersdb.Departments.find_one({"_id":ObjectId(id)})) 

@departments.post("/departments/{id}")
async def delete_department(id):
    conn.usersdb.Departments.find_one_and_delete({"_id":ObjectId(id)})
    return "user succssFully deleted" 