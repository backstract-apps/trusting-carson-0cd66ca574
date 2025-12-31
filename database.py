

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-294b6ca422a448d6ad5678c91a805d51-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjcxMzkxMzYsInAiOnsicm9hIjp7Im5zIjpbImMwMTgyYWJiLTk2OTEtNGZlMS1iNTM1LWRjODE4MDgzZjYzZCJdfSwicnciOnsibnMiOlsiYzAxODJhYmItOTY5MS00ZmUxLWI1MzUtZGM4MTgwODNmNjNkIl19fSwicmlkIjoiMWQ4YzY1ZDctMWIzZS00NzM4LWFlNmMtNmYwNWZiM2I5YTM0In0.bA0EzNrDLeQWrWLM7wQoC78PUk64k0q_oDMlGTWXYrJ8QeYo_HGYI3z3ePPpK4CtcbxQ7SrhCUhKMwTQ8gUHBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

