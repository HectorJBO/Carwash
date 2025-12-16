import os

SECRET_KEY = os.environ.get("SECRET_KEY", "mi_clave_secreta_default")

SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///carwash.db")
SQLALCHEMY_TRACK_MODIFICATIONS = False

SESSION_COOKIE_SECURE = True
PERMANENT_SESSION_LIFETIME = 3600  
