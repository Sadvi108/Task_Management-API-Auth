class Config:
    SECRET_KEY = 'your-secret-key-here'  # Change this to a secure key
    SQLALCHEMY_DATABASE_URI = 'sqlite:///task_manager.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = 'your-jwt-secret-key-here'  # Change this to a secure key
