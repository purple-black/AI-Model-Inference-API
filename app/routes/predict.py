from fastapi import APIRouter, Request
from loguru import logger

from app.models.schema import InputData, PredictionResponse
from app.services.model_service import predict_sentiment

from app.core.limiter import limiter

router = APIRouter()


@router.post("/predict", response_model=PredictionResponse)
@limiter.limit("5/minute")
async def predict(request: Request, data: InputData):
    logger.info("Request received at /predict")

    try:
        result = predict_sentiment(data.text)

        return {
            "success": True,
            "data": result,
            "error": None
        }

    except Exception as e:
        logger.error(f"Model error: {e}")

        return {
            "success": False,
            "data": None,
            "error": str(e)
        }
