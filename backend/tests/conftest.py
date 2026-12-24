
import pytest

from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import sessionmaker

from fastapi.testclient import TestClient

from app.core.config import settings
from app.db.session import get_db
from app.main import app


# Always use the separate test database.
TEST_DATABASE_URL = make_url(settings.database_url).set(
    database="medislot_test"
)

test_engine = create_engine(TEST_DATABASE_URL)

TestingSessionLocal = sessionmaker(
    bind=test_engine,
    autoflush=False,
    autocommit=False
)


@pytest.fixture
def client():
    # Start a transaction for this test.
    connection = test_engine.connect()
    transaction = connection.begin()

    # Use the test database connection for API requests.
    def override_get_db():
        db = TestingSessionLocal(bind=connection)
        try:
            yield db
        finally:
            db.close()

    # Replace the application's normal database dependency.
    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        # Restore the original dependency.
        app.dependency_overrides.pop(get_db, None)

        # Undo all database changes made during this test.
        transaction.rollback()
        connection.close()
