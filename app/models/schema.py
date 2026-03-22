from pydantic import BaseModel

class InputData(BaseModel):
    text: str

class PredictionResponse(BaseModel):
    success: bool
    data: dict | None
    error: str | None
