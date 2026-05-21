from fastapi import FastAPI
from routes.users import user
from routes.departments import departments
app =  FastAPI()
app.include_router(user)
app.include_router(departments)

@app.get("/")
async def open_python_project():
    return "hello python"

@app.get("/health")
async def open_python_project()->object:
    return {"status":200,"message":"success"}