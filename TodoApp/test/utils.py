from sqlalchemy import create_engine, text
from sqlalchemy.pool import StaticPool
from database import Base
from sqlalchemy.orm import sessionmaker
import pytest
from fastapi.testclient import TestClient 
from main import app
from models import Todos, Users
from routers.auth import bcrypt_context 

SQLALCHEMY_DATABASE_URL = "sqlite:///./testdb.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}, # disables that restriction so that your test client (which might be running in a different thread) can safely interact with the DB.
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False, # meaning you'll need to explicitly call db.commit() to persist changes to the database.
    autoflush=False, # Prevents SQLAlchemy from automatically flushing changes (i.e., pushing them to the DB) before queries.
    bind=engine) # Associates the session factory with the engine created above

Base.metadata.create_all(bind=engine) # Base is the declarative base from database.py, and Base.metadata holds the schema information for all models.
# create_all(bind=engine) -> Executes SQL commands to create tables in the connected database (here: testdb.db) if they don’t exist.

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

def override_get_current_user():
    return {'username': 'furkan', 'id': 1, 'user_role': 'admin'}

client = TestClient(app)

@pytest.fixture
def test_todo():
    todo = Todos(
        title = "Learn to code!",
        description = "Need to learn everyday!",
        priority = 5,
        complete = True,
        owner_id = 1,
    )

    db = TestingSessionLocal()
    db.add(todo)
    db.commit()
    yield todo
    with engine.connect() as connection:
        connection.execute(text("DELETE FROM todos;"))
        connection.commit()


@pytest.fixture
def test_user():
    db = TestingSessionLocal()
    # Eğer aynı email'e sahip kullanıcı varsa sil
    existing_user = db.query(Users).filter(Users.email == "codingwithrobytest@email.com").first()
    if existing_user:
        db.delete(existing_user)
        db.commit()

    user = Users(
        username = "codingwithrobytest",
        email = "codingwithrobytest@email.com",
        first_name = "Eric",
        last_name = "Roby",
        hashed_password = bcrypt_context.hash("testpassword"),
        role = "admin",
        phone_number = "(111)-111-1111" 
    )
    db = TestingSessionLocal()
    db.add(user)
    db.commit()
    yield user
    with engine.connect() as connection:
        connection.execute(text("DELETE FROM users;"))
        connection.commit()