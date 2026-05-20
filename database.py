

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-2e1fd04b8dc647bfb0d75f5fb1bf8a95-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzkyNTI1MjgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWU0M2I2LWZlMDEtNzk4NS1hMzdkLThkY2RkNGQ0NDNhOSJdfSwicnciOnsibnMiOlsiMDE5ZTQzYjYtZmUwMS03OTg1LWEzN2QtOGRjZGQ0ZDQ0M2E5Il19fSwicmlkIjoiMGExM2NlMTQtZjg3ZS00ODU2LTljZGYtNjE2ZDNmZWVmZjgxIn0.vUwgYHtSP449xfFc9xVls69kE1gRCxwp05vAJdGhtfG-OL9FMYIHt3iXjbkGTAxbuA1VCTrbX7dKyCy69WQHDg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

