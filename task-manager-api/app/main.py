from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Task Manager API initialized"}

@app.get("/info")
def get_info():
    return {
        "project": "Task Manager API",
        "version": "0.1",
        "description": "Simple task manager to get me goin' with FastAPI",
        "author": "7PhantomRider"
    }