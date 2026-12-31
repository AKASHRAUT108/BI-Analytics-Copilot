from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker 

from backend.app.core.config import settings 

#create the database engine 
engine=create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
)

#create a reusable session factory 
SessionLocal=sessionmaker(
    bind=engine, 
    autoflush=False, 
    autocommit=False, 
)

#provide a database session to api endpoint 
def get_db():
    db=SessionLocal()
    try:
        yield db 
    finally:
        db.close()
