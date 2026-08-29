import os
from fastapi import FastAPI, Response
from fastapi.responses import JSONResponse
from typing import Optional
from pydantic import BaseModel
from sqlmodel import Field, Session, SQLModel, create_engine, select
from contextlib import asynccontextmanager
from dotenv import load_dotenv

load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    create_tasks()
    yield

app = FastAPI(lifespan=lifespan)

class Task(SQLModel, table=True):
    __tablename__ = "tasks"
    id: int |None = Field(default=None, primary_key=True)
    title: str
    done: bool = False

DATABASE_URL = os.environ["DATABASE_URL"]

engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def create_tasks():
    task_1 = Task(title="Workout at the gym")
    task_2 = Task(title="Go to class")
    task_3 = Task(title="Get some sleep")

    with Session(engine) as session:
        existing = session.exec(select(Task)).first()
        if existing is not None:
            return
        session.add(task_1)
        session.add(task_2)
        session.add(task_3)
        session.commit()

class TaskCreate(BaseModel):
    title: str

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    done: Optional[bool] = None

@app.get("/")
async def root():
    return {"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.get("/tasks")
async def task():
    with Session(engine) as session:
        results = session.exec(select(Task)).all()
        #print(results)
        return results


@app.get("/tasks/{id}")
async def getTaskByID(id: int):
    with Session(engine) as session:
        task = session.get(Task, id)
        if task is None:
            return JSONResponse(status_code=404, content={"error": f"Task {id} not found"})
        return task
    

@app.post("/tasks", status_code=201)
async def createTask(task: TaskCreate):
    with Session(engine) as session:
        if not task.title.strip():
            return JSONResponse(status_code=400, content={"error": "Empty/Invalid Body"})
        new_task = Task(title=task.title)
        session.add(new_task)
        session.commit()
        session.refresh(new_task)
        return new_task

@app.put("/tasks/{id}")
async def updateTask(id: int, updates: TaskUpdate):
    with Session(engine) as session:
        if (updates.title is None and updates.done is None) or (updates.title is not None and not updates.title.strip()):
            return JSONResponse(status_code=400, content={"error": "Empty/Invalid Body"})
        task = session.get(Task, id)
        if task is None:
            return JSONResponse(status_code=404, content={"error": f"Task {id} not found"})
        if updates.title is not None:
            task.title = updates.title
        if updates.done is not None:
            task.done = updates.done
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

@app.delete("/tasks/{id}")
async def deleteTask(id: int):
    with Session(engine) as session:
        task = session.get(Task, id)
        if task is None:
            return JSONResponse(status_code=404, content={"error": f"Task {id} not found"})
        session.delete(task)
        session.commit()
        return Response(status_code=204)