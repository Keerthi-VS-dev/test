from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models, schemas, crud
from database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@app.post("/Employees", response_model=schemas.EmployeeResponse)
def create(employee: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    return crud.create_employee(db, employee)


@app.get("/Employees", response_model=list[schemas.EmployeeResponse])
def read_all(db: Session = Depends(get_db)):
    return crud.get_employees(db)




@app.get("/Employees/{id}", response_model=schemas.EmployeeResponse)
def read_one(id: int, db: Session = Depends(get_db)):
    employee = crud.get_employee_by_id(db, id)  # ✔ CORRECT FUNCTION
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee



@app.put("/Employees/{id}", response_model=schemas.EmployeeResponse)
def update(id: int, employee: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    updated = crud.update_employee(db, id, employee)
    if not updated:
        raise HTTPException(status_code=404, detail="Employee not found")
    return updated



@app.delete("/Employees/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_employee(db, id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"message": "Employee deleted successfully"}
