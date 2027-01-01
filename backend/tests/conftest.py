
import pytest

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.api.dependencies import get_current_business, get_current_user
from app.database.connection import Base, get_db
from app.models import User, Business, BusinessMembership


@pytest.fixture
def db_session():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    Base.metadata.create_all(bind=engine)

    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=engine,
    )

    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)
        engine.dispose()


@pytest.fixture
def client(db_session, test_user):
    app = FastAPI()

    @app.get("/businesses/{business_id}")
    def read_business(
        business: Business = Depends(get_current_business),
    ):
        return {
            "id": str(business.id),
            "name": business.name,
        }

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db
    app.dependency_overrides[get_current_user] = lambda: test_user


    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


@pytest.fixture
def test_user(db_session):
    user = User(
        full_name="Test User",
        email="test@example.com",
        hashed_password="test-hash",
    )

    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)

    return user


@pytest.fixture
def test_business(db_session):
    business = Business(
        name="Test Shop",
        business_type="Retail",
    )

    db_session.add(business)
    db_session.commit()
    db_session.refresh(business)

    return business


@pytest.fixture
def test_membership(db_session, test_user, test_business):
    membership = BusinessMembership(
        user_id=test_user.id,
        business_id=test_business.id,
        role="owner",
        is_active=True,
    )

    db_session.add(membership)
    db_session.commit()
    db_session.refresh(membership)

    return membership
