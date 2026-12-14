
from pathlib import Path

from sqlalchemy import text

from emp_mgmt_python.database.database import Database


class EmployeeDBContext:
    def __init__(self):
        self.path = Path(__file__).parent / "employeemgmr.db"
        print(f"Database path: {self.path}")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        database_url = f"sqlite:///{self.path.as_posix()}"
        self.db = Database(database_url)

    def initialize_database(self):
        self.db.Base.metadata.create_all(bind=self.db.engine)
        with self.db.engine.connect() as connection:
            connection.execute(text("""
                create table if not exists employees (
                    id integer primary key autoincrement,
                    first_name text not null,
                    last_name text not null unique,
                    email text not null unique,
                    phone_number text not null unique,
                    hire_date text not null,
                    job_title text not null,
                    salary real not null
                )
            """))