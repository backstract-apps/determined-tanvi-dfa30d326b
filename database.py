

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-49e3cfd44b0448ecbaf69fc33cbd604a-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY2MzUxMjQsInAiOnsicm9hIjp7Im5zIjpbIjJmM2I1MTRkLTUzMTYtNGYxNS1iOTE5LWM2ZGJmNTUwMTI3OSJdfSwicnciOnsibnMiOlsiMmYzYjUxNGQtNTMxNi00ZjE1LWI5MTktYzZkYmY1NTAxMjc5Il19fSwicmlkIjoiYWExMDBkYzEtMjc0ZS00NDI3LWJmNWMtYzQzZTI2MmY2YzMzIn0.7wpomH0tJZWDo0IBONQeJ_UP5q46xV-TsCcCMCPfUYXUqhQpxI5jPUvh38mf6D2d1VvGcXnFRQXPW1JsVBhlDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

