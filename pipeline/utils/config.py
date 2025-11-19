import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Database connection info
    db_user: str = "myuser"
    db_password: str = "mypassword"
    db_host: str = "localhost"
    db_port: int = 5432
    db_name: str = "ecommerce_db"

    # Data directory path
    data_path: str = os.path.join(os.getcwd(), "data")

    model_config = {
        "env_file": ".env",
        "extra": "ignore"
    }

# 👇 THIS LINE IS CRITICAL. YOU ARE LIKELY MISSING THIS.
settings = Settings()