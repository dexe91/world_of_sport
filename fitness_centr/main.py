from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI()

USERS: dict[dict[str, str, int, bool]] = {}

class RegistationRequest(BaseModel):
    name: str = "ФИО"
    passport: int
    abonement: str = "Абонемент"
    paid: bool = False

@app.get("/")
def helloworld():
    return HTTPException(status_code=200)

@app.post("/register/")
def registration_user(reg: RegistationRequest):
    if reg.passport in USERS:
        raise HTTPException (
            status_code=400,
            detail="Пользователь с таким паспортом уже существует"
        )
    user = {
        "name": reg.name,
        "passport": reg.passport,
        "abonement": reg.abonement,
        "paid": reg.paid
    }
    USERS[reg.passport] = user

    return {
        "message": "Пользователь успешно добавлен",
        "user": user
    }