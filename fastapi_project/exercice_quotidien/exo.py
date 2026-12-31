from fastapi import FastAPI

app = FastAPI()

@app.get("/patient/{identifiant}")
def obtenir_patient(identifiant : int) :
    return {"identifiant" : identifiant, "nom" : "Alice"}
