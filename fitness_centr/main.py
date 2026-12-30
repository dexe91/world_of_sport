from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

USERS: dict[str, dict] = {}

class RegistationRequest(BaseModel):
    full_name: str
    age: int
    phone: str
    email: str | None = None
    abonement: str = "Абонемент"
    goal: str
    experience: str
    notes: str | None = None
    paid: bool = False

@app.get("/api/")
def helloworld():
    return HTTPException(status_code=200)

@app.post("/api/register")
def registration_user(reg: RegistationRequest):
    if reg.phone in USERS:
        raise HTTPException (
            status_code=400,
            detail="Пользователь с таким номером телефона уже существует")

    user = reg.model_dump()
    USERS[reg.phone] = user

    return {
        "message": "Пользователь успешно добавлен",
        "user": user
    }

@app.post("/api/clients")
def all_clients():
    return {
        "users": USERS
    } 