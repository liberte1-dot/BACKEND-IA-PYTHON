from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr, field_validator, ConfigDict

app = FastAPI()

class PatientCreate(BaseModel) :
    id : str = Field(min_length = 1, max_length = 15)
    nom : str = Field(min_length = 2, max_length = 50)
    
    @field_validator("nom")
    @classmethod
    def nettoyer_nom(cls, valeur) :
        return valeur.strip()
        
    age : int = Field(ge = 0, le = 120)
    email : EmailStr
    temperature : float = Field(ge=30, le = 45)
    
patient = PatientCreate(
    nom="     Alix     ",
    age=15,
    email="alix@gmail.com",
    temperature=37.2
)

class PatientUpdate(BaseModel) :
    nom : str = field(min_length = 2, max_lentgh = 50)
    age : int = Field(ge = 0, le = 120)
    email : EmailStr
    temperature : float = Field(ge = 30, le = 45)

@app.post("/patients")
def creer_patient(patient: PatientCreate):

    return {
        "message": "Patient créé avec succès",
        "patient": patient
    }

class Symptome(BaseModel):
    nom: str
    intensite: int
    
class JournalierCreate(BaseModel):

    patient_id: int

    symptomes: list[Symptome]

    mesures: dict[str, float]


class UserCreate(BaseModel):

    nom: str

    email: EmailStr

    password: str
    
    
    
class UserResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int

    nom: str

    email: EmailStr
    
    
user = {
    "id": 1,
    "nom": "Alix",
    "email": "alix@gmail.com",
    "password": "123456"
}

response = UserResponse.model_validate(user)

print({"valeur" : response.model_dump(), "type" : type(response.model_dump())})

@app.put("/patients/{patient_id}")
def remplacer_patient(patient_id : int, data : PatientUpdate) :
    return {
        "message" : "Patient remplace avec succes",
        "id" : patient_id,
        "nouvelle_information" : data
    }
