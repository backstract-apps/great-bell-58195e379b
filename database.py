

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-0d6aa5ccab71447e9717f0b7ef8750f7-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njk1MzM4NzYsInAiOnsicm9hIjp7Im5zIjpbImM3YzU4NDkxLWNhOTEtNDNkYS05NGM3LTM2MjcyODlmMDg4MyJdfSwicnciOnsibnMiOlsiYzdjNTg0OTEtY2E5MS00M2RhLTk0YzctMzYyNzI4OWYwODgzIl19fSwicmlkIjoiZTZiMmEyMTAtZmE3Ny00OGM2LWE4NzYtZThkZGQ2NTBmMWZmIn0.O4ag2tSRImnyMT4u3_fiVzTrPhSDhWuB69zC0iOY5xRWMNOM_--d8-n4xPXUk0W86G7WXIq0raGfn06ocaUZCQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

