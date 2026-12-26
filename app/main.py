from fastapi import FastAPI
from app.routers import users
app = FastAPI()


app.include_router(
    users.router,
    prefix="/users",
    tags=["users"]  
)

@app.get("/")
def home():
    return {"message" : "Welcome to fast api"}




@app.get("/lobbies/{lobby_id}")
def get__lobby(lobby_id: int):
    return {
        "lobby_id" : lobby_id,
        "name " : "Gamming lounge",
    }




@app.get("/lobbies")
def get_lobbies(limit : int = 10):
    return {
        "lobbies" : "List of lobbies",
        "limit" : limit
    }




from pydantic import BaseModel

class Lobbycreate(BaseModel):
    name : str 
    discription : str
    max_members : int

@app.post("/lobbies")
def create_lobby( lobby : Lobbycreate):
    return {
        "message" : "Lobby created successfully",
        "lobby" : lobby
    }

