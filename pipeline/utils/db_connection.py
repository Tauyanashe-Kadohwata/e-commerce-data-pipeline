from sqlalchemy import create_engine, Engine
from .config import settings

def get_db_engine() -> Engine:
    """
    Constructs and returns the SQLAlchemy Engine using settings.
    Args:
        None    
    Returns:
        Engine: SQLAlchemy Engine instance connected to the database.
    """
    db_url = (
        f"postgresql://{settings.db_user}:{settings.db_password}"
        f"@{settings.db_host}:{settings.db_port}/{settings.db_name}"
    )

    return create_engine(db_url)