# api_server.py
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
from classify_and_respond import respond

app = FastAPI()

class QuestionRequest(BaseModel):
    question: str

@app.post("/classify")
def classify_endpoint(req: QuestionRequest):
    return {"response": respond(req.question)}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
