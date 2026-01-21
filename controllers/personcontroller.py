from fastapi import APIRouter, HTTPException
from models.personmodel import Person
from repositories.person_repository_mssql import PersonRepositoryMSSQL

router = APIRouter()
repo = PersonRepositoryMSSQL()

@router.post("/persons")
def create_person(person: Person):
    repo.create(person)
    return {"message": "Person created"}

@router.get("/persons")
async def get_persons():
    return repo.get_all()

@router.get("/persons/{person_id}")
def get_person(person_id: int):
    person = repo.get_by_id(person_id)
    if not person:
        raise HTTPException(status_code=404, detail="Person not found")
    return person

@router.put("/persons/{person_id}")
def update_person(person_id: int, person: Person):
    if not repo.update(person_id, person):
        raise HTTPException(status_code=404, detail="Person not found")
    return {"message": "Person updated"}

@router.delete("/persons/{person_id}")
def delete_person(person_id: int):
    if not repo.delete(person_id):
        raise HTTPException(status_code=404, detail="Person not found")
    return {"message": "Person deleted"}
