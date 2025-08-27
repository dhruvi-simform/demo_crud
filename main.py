from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.database import engine
from app.models import book as book_model
from app.routes.book import router as book_router

# Create the database tables
book_model.Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(
    title="Book Management API",
    description="A simple FastAPI CRUD application for managing books",
    version="0.1.0",
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(book_router)

print("PR trigger testing take 1")
print("PR trigger testing take 2")

# Root endpoint
@app.get("/", tags=["root"])
async def root():
    """
    Root endpoint that returns a welcome message
    """
    return {"message": "Welcome to the Book Management API"}

# Run with: uvicorn main:app --reload