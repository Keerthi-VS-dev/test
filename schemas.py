from pydantic import BaseModel

class EmployeeCreate(BaseModel):
    name: str
    email: str
    is_present: bool

class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: str
    is_present: bool

    class Config:
        orm_mode = True