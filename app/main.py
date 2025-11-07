# File: backend/app/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# --- Import API Routers ---
from .api import chat
from .api import ingest

# --- Import Services to Initialize ---
# This is the fix.
# The 'chat' router already imports 'gemini_service' via its own file.
# But nothing was importing our new vector store.
# This line ensures the vector_store_service singleton is created
# and initialized (running its __init__) when the app boots up.
from .services import vector_store_service

# Create the FastAPI app instance
app = FastAPI(title="RAG Application API", version="0.1.0")

# --- CORS (Cross-Origin Resource Sharing) ---
# This is crucial for allowing our React frontend
# (running on a different port) to talk to our backend.

origins = [
    "http://localhost:3000",  # The default port for React dev server
    "http://localhost:3001",  # Just in case you use a different one
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # Allows specific origins
    allow_credentials=True, # Allows cookies (if we use them later)
    allow_methods=["*"],    # Allows all methods (GET, POST, etc.)
    allow_headers=["*"],    # Allows all headers
)

# --- API Routers ---
# We "include" the router from our chat.py file.
# We add a 'prefix' so all routes in that file
# will start with /api/v1
app.include_router(chat.router, prefix="/api/v1")
app.include_router(ingest.router, prefix="/api/v1")


@app.get("/", tags=["Root"])
async def read_root():
    """
    Root endpoint to check if the API is running.
    """
    # A simple JSON response
    return {"status": "online", "message": "Welcome to the RAG API, dude!"}