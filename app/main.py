from fastapi import FastAPI
from app.api.v1 import tasks, user,auth
app = FastAPI(title="TaskManager Pro")


# app.include_router(tasks.router)
app.include_router(tasks.router, prefix="/tasks", tags=["Tasks"])
app.include_router(user.router, prefix="/users", tags=["Users"])
app.include_router(auth.router, prefix="/auth", tags=["Auth"])

@app.get("/")
async def root():
    return {"message": "TaskManager API is running"}
