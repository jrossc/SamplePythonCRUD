from typing import List, Optional
from models.personmodel import Person

class PersonRepository:
    def create(self, person: Person) -> None:
        raise NotImplementedError

    def get_all(self) -> List[dict]:
        raise NotImplementedError

    def get_by_id(self, person_id: int) -> Optional[dict]:
        raise NotImplementedError

    def update(self, person_id: int, person: Person) -> bool:
        raise NotImplementedError

    def delete(self, person_id: int) -> bool:
        raise NotImplementedError
