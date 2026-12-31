from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title = "Mon API")
@app.get("/")
def acceuil() :
    return {
        "message" : "Bienvennu sur mon application",
    }
    
@app.get("/bonjour")
def bonjour() :
    return {
     "message" : "bonjour"
    }
    
    
@app.get("/patients/{patient_id}")
def lire_patient(patient_id : int) -> dict[str, int] :
    return {"patient_id" : patient_id}
    
class PatientCreate(BaseModel) :
    nom : str
    age : int
    
@app.post("/patients", status_code=201)
def creer_patient(patient : PatientCreate) -> dict[str, str | None | int | float | PatientCreate] :
    return {
        "message" : "Patient recu",
        "patient" : patient
    }
    
@app.get("/addition")
def addition(a : int, b : int) -> dict[str, int] :
   """Pour cette fonction on a utiliser des parametres query"""
   resultat = a + b
   return {
    "a" : a,
    "b" : b,
    "resultat" : resultat
   }
   
from typing import Optional
class PatientCreate(BaseModel):
    nom: str = Field(min_length=2, max_length=100)
    age: int = Field(ge=18, le=120)
    email: str
    telephone: Optional[str] = None
    temperature: float = Field(gt=30, lt=43)
