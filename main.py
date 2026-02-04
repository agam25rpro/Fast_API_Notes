from fastapi import FastAPI, Path , HTTPException , Query
from pydantic import BaseModel, Field , computed_field 
from typing import Annotated,Literal, Optional
from fastapi.responses import JSONResponse



import json

app = FastAPI()

class Patient(BaseModel):


    id: Annotated[str, Field(..., description="Unique ID of the patient", examples=["P001"])]
    name:Annotated[str, Field(..., description="Name of the patient", examples=["John Doe"])]
    city:Annotated[str, Field(..., description="City of the patient", examples=["New York"])]
    age: Annotated[int, Field(..., gt= 0, lt = 120,description="Age of the patient", examples=[30])]
    gender: Annotated[Literal['Male','Female','Other'], Field(..., description="Gender of the patient", examples=["Male","Female","Other"])]
    height: Annotated[float, Field(..., gt=0 , description="Height of the patient in meters", examples=[1.75])]
    weight: Annotated[float, Field(..., gt=0 , description="Weight of the patient in kilograms", examples=[70.5])]

    @computed_field
    @property

    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)
    
    @computed_field
    @property
    def verdict(self)-> str:
        if self.bmi < 18.5:
            return "Underweight"
        elif 18.5 <= self.bmi < 24.9:
            return "Normal weight"
        elif 25 <= self.bmi < 29.9:
            return "Overweight"
        else:
            return "Obesity"
        

#pydantic modeel for PUT and update

class PatientUpdate(BaseModel):
    name: Annotated[Optional[str],Field(default=None)]
    city: Annotated[Optional[str],Field(default=None)]
    age: Annotated[Optional[int],Field(default=None, gt= 0, lt = 120)]
    gender: Annotated[Optional[Literal['Male','Female','Other']],Field(default=None)]
    height: Annotated[Optional[float],Field(default=None, gt=0 )]
    weight: Annotated[Optional[float],Field(default=None, gt=0 )]   

def load_data():
    with open('patients.json','r') as f:
        data = json.load(f)
    return data
def save_data(data):
    with open('patients.json','w') as f:
        json.dump(data,f)


@app.get("/")

def hello_world():
    return {"message": "Patient management system API"}

@app.get("/about")
def about():
    return {"message": "Fully functional API to manage patients records"}

@app.get('/view')
def view():
    data = load_data()
    return data

@app.get('/patient/{patient_id}')
def view_patient(patient_id:str = Path(..., description = "ID of the patient to view",example  = "P001")):
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    else: 
        raise HTTPException(status_code=404, detail="Patient not found")
    
@app.get("/sort")
def sort_patients(sort_by:str = Query(..., description= 'sort on the basis of height , weight or bmi'),order:str = Query('asc',description='sort in asc or dsc')):
    data = load_data()
    valid_fields = ['height','weight','bmi']
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid sort field select from {valid_fields}")
    
    if order not in ['asc','dsc']:
        raise HTTPException(status_code=400, detail="Invalid order select from 'asc' or 'dsc'") 
    
    reverse_order = True if order == 'dsc' else False
    sorted_data = sorted(data.items(), key=lambda x: x[1][sort_by], reverse=reverse_order)
    return dict(sorted_data)

@app.post('/create')
def create_patient(patient:Patient):
    #loading
    data = load_data()
    #check if he exists
    if patient.id in data:
        raise HTTPException(status_code=400, detail="Patient with this ID already exists")
    # add new to the db
    data[patient.id] = patient.model_dump(exclude = ['id'])
    save_data(data)
    return JSONResponse(status_code=201, content={"message": "Patient record created successfully"})


@app.put('/edit/{patient_id}')
def update_patient(patient_id: str, patient_update: PatientUpdate):

    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient not found')
    
    existing_patient_info = data[patient_id]

    updated_patient_info = patient_update.model_dump(exclude_unset=True)

    for key, value in updated_patient_info.items():
        existing_patient_info[key] = value

    #existing_patient_info -> pydantic object -> updated bmi + verdict
    existing_patient_info['id'] = patient_id
    patient_pydandic_obj = Patient(**existing_patient_info)
    #-> pydantic object -> dict
    existing_patient_info = patient_pydandic_obj.model_dump(exclude='id')

    # add this dict to data
    data[patient_id] = existing_patient_info

    # save data
    save_data(data)

    return JSONResponse(status_code=200, content={'message':'patient updated'})


@app.delete('/delete/{patient_id}')
def delete_patient(patient_id: str):

    # load data
    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient not found')
    
    del data[patient_id]

    save_data(data)

    return JSONResponse(status_code=200, content={'message':'patient deleted'})