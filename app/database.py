import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session

load_dotenv()
engine = create_engine(os.environ["DATABASE_URL"])

class Base(DeclarativeBase):
    pass

def get_db():
    """Dependency FastAPI: membuka Session, yield, lalu menutupnya."""
    db = Session(engine)
    try:
        yield db
    finally:
        db.close()
