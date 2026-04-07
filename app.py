from fastapi import FastAPI
from pydantic import BaseModel
from agent import review_code

app = FastAPI()

class CodeRequest(BaseModel):
    code: str

@app.post("/review")
def review(req: CodeRequest):
    result = review_code(req.code)
    return {"response": result}