# File: backend/app/api/chat.py

from fastapi import APIRouter
from pydantic import BaseModel, Field
from ..services.gemini_service import gemini_service

# --- API Router ---
# We create a router for this section of the API
router = APIRouter()


# --- Pydantic Models ---
# These models define the expected shape of our API request/response data.
# FastAPI uses these for automatic validation.

class ChatRequest(BaseModel):
    """
    The request model for the chat endpoint.
    """
    prompt: str = Field(
        ...,
        min_length=1,
        max_length=5000,
        examples=["Hello, who are you?"]
    )


class ChatResponse(BaseModel):
    """
    The response model for the chat endpoint.
    """
    response: str


# --- API Endpoint ---
@router.post(
    "/chat",
    response_model=ChatResponse,
    tags=["Chat"]
)
async def handle_chat(request: ChatRequest):
    """
    Main chat endpoint.

    Receives a prompt from the user, gets a response from the
    Gemini service, and returns it.
    """
    # 1. Get the prompt from the validated request
    prompt = request.prompt

    # 2. Call our async Gemini service
    # The 'await' is crucial here!
    ai_response = await gemini_service.generate_text_async(prompt)

    # 3. Return the response in the specified format
    return ChatResponse(response=ai_response)