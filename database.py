import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = os.getenv(
    "DATABASE_URL",
"postgresql+psycopg2://student_database_s2r0_user:ZhYRpgFxj6rXw1GdL3TsdSsSRTyTucN9@dpg-dcq9mnbrjlhs73fl1ljg-a.virginia-postgres.render.com/student_database_s2r0",
)
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {},
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
