from fastapi import FastAPI
from app.database import Base, engine   
from app.routers import auth, applications  
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="JobTrackr API",
    description="Track job applications with JWT auth, full CRUD, and stats.",
    version="1.0.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(applications.router)

@app.get("/", tags=["Health"])
def root():
    return {"status": "ok", "docs": "/docs"}