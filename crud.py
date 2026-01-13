from sqlalchemy.orm import Session
import models, schemas

def create_employee(db: Session, employee: schemas.EmployeeCreate):
    new_employee = models.Employee(
        name=employee.name,
        email=employee.email,
        is_present=employee.is_present
    )
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)
    return new_employee

# READ ALL
def get_employees(db: Session):
    return db.query(models.Employee).all()

# READ ONE
def get_employee_by_id(db: Session, employee_id: int):
    return db.query(models.Employee)\
             .filter(models.Employee.id == employee_id)\
             .first()

# UPDATE
def update_employee(db: Session, employee_id: int, employee: schemas.EmployeeCreate):
    db_employee = get_employee_by_id(db, employee_id)
    if not db_employee:
        return None

    db_employee.name = employee.name
    db_employee.email = employee.email
    db_employee.is_present = employee.is_present

    db.commit()
    db.refresh(db_employee)
    return db_employee

# DELETE
def delete_employee(db: Session, employee_id: int):
    db_employee = get_employee_by_id(db, employee_id)
    if not db_employee:
        return None

    db.delete(db_employee)
    db.commit()
    return db_employee
