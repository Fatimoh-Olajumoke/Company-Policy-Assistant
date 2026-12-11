import os
import uvicorn

from app.generator import generate_answer
from app.retrieval import search_policies
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from google.genai.errors import APIError

load_dotenv()

app = FastAPI(
    title="Company Policy Q&A Assistant", 
    description="An AI assistant that answers questions using company policies.",
    version="1.0.0"
)
class AskRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        max_length=1000
    )
                                                                                                                                                                                                                                                                                                                                                                                                                              
@app.get("/health")                                                                                                 
def health_check():
    return {"status": "ok"} 

@app.post("/ask")
def ask_question(request: AskRequest):
    try:
        results = search_policies(request.question)

        answer = generate_answer(
            request.question,
            results
        )

        return {
            "question": request.question,
            "answer": answer,
            "sources": results
        }

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except APIError:
        raise HTTPException(
            status_code=503,
            detail="The AI service is temporarily unavailable. Please try again later."
        )
 

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=port
    )                                                                                                                                                                                                                                                



