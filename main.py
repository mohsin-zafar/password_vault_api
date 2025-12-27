from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routes import router

# Create tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(
    title="Password Vault API",
    description="A simple and secure password vault API built with FastAPI and SQLAlchemy",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(router)


@app.get("/")
def root():
    return {
        "message": "Welcome to Password Vault API",
        "docs": "/docs",
        "endpoints": {
            "create": "POST /passwords/",
            "list": "GET /passwords/",
            "get": "GET /passwords/{password_id}",
            "update": "PUT /passwords/{password_id}",
            "delete": "DELETE /passwords/{password_id}"
        }
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
