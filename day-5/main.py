from fastapi import FastAPI
from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

app = FastAPI()

DATABASE_URL = "sqlite:///./app.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

Base = declarative_base()


class Note(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    content = Column(String)
    created_at = Column(DateTime, default=datetime.now)


Base.metadata.create_all(bind=engine)

SessionLocal = sessionmaker(
    autocommit=False,
  
    bind=engine
)

db = SessionLocal()
if db.query(Note).count() == 0:

    notes = [
        Note(
            title="database",
            content="Understand how datas are stored internally."
        ),
        Note(
            title="DSA",
            content="Understand the data and how it is stored internally"
        )
    ]

    db.add_all(notes)
    db.commit()

db.close()

@app.get("/")
def home():
    return {
        "message": "Database connected successfully"
    }