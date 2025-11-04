import os
from datetime import timedelta

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    # Database
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", f"sqlite:///{os.path.join(BASE_DIR, 'task_manager.db')}")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Flask secret & JWT
    SECRET_KEY = os.getenv("SECRET_KEY", "change-me-to-a-secure-random-value")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "change-me-too")
    JWT_ALGORITHM = "HS256"

    # Token expiry
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(minutes=int(os.getenv("JWT_ACCESS_MINUTES", 60)))
    JWT_REFRESH_TOKEN_EXPIRES = timedelta(days=int(os.getenv("JWT_REFRESH_DAYS", 7)))

    # Flask-Migrate (optional)
    MIGRATE_REPO = os.getenv("MIGRATE_REPO", "migrations")
