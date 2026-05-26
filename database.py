

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-4f1247af5715421791ad7a8821346e8f-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzg4MzkzMTcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWUyYjE1LWUyMDEtN2Q0Mi1iM2NhLTI3ZjFkNGU0NjQxMSJdfSwicnciOnsibnMiOlsiMDE5ZTJiMTUtZTIwMS03ZDQyLWIzY2EtMjdmMWQ0ZTQ2NDExIl19fSwicmlkIjoiYTRhNDllMWUtNGQyYy00OGYxLTk0NWUtZTU5NWMyMDVjZDJlIn0.RBmbDV9XIg7bE8D3nHNNogNkSpQobI2fXEw7cemzvSdMC64LncxQm6A8dip2tUl5Ra-gxiuRsZ8uzQCuwfgdBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

