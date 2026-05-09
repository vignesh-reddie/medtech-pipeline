from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Patient(BaseModel):
    patient_id: str
    first_name: str
    last_name: str
    gender: str
    birth_date: str

@app.get("/")
def home():
    return {"message": "FHIR API Running Successfully"}

@app.post("/patient")
def create_patient(patient: Patient):
    return {
        "status": "success",
        "data": patient
    }