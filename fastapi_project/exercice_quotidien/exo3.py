from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict

class UserCreate(BaseModel) :
    nom : str
    email : str
    password : str
    
class UserResponse(BaseModel) :
    model_config = ConfigDict(from_attributes=True)
    
    id : int
    nom : str
    email : str
    
@app.post("/users", response_model=UserResponse)
def creer_user(data: UserCreate):
    # Exemple uniquement : l'enregistrement sera fait dans un service
    user = {
        "id": 1,
        "nom": data.nom,
        "email": data.email,
        "password": data.password
    }
    return user # password ne sera pas exposé par UserResponse
