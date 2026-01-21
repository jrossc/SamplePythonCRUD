from dataaccess.db import get_connection
from models.personmodel import Person
from repositories.person_repository import PersonRepository

class PersonRepositoryMSSQL(PersonRepository):

    def create(self, person: Person) -> None:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "EXEC usp_Person_Create ?, ?",
            person.first_name,
            person.last_name
        )
        conn.commit()
        conn.close()

    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("EXEC usp_Person_GetAll")
        rows = cursor.fetchall()
        conn.close()

        return [
            {"id": r.Id, "first_name": r.FirstName, "last_name": r.LastName}
            for r in rows
        ]

    def get_by_id(self, person_id: int):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("EXEC usp_Person_GetById ?", person_id)
        row = cursor.fetchone()
        conn.close()

        if not row:
            return None

        return {
            "id": row.Id,
            "first_name": row.FirstName,
            "last_name": row.LastName
        }

    def update(self, person_id: int, person: Person) -> bool:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "EXEC usp_Person_Update ?, ?, ?",
            person_id,
            person.first_name,
            person.last_name
        )
        conn.commit()
        affected = cursor.rowcount
        conn.close()
        return affected > 0

    def delete(self, person_id: int) -> bool:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("EXEC usp_Person_Delete ?", person_id)
        conn.commit()
        affected = cursor.rowcount
        conn.close()
        return affected > 0
