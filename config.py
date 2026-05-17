import os

class Config:
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(BASE_DIR, 'college_hub.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET = 'college-project-hub-secret-key-2026'
    JWT_EXPIRATION_HOURS = 24
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB max
