from fastapi import FastAPI, Request
import time
import uuid

from loguru import logger
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.routes import predict
from app.core.logging import setup_logging

from app.core.limiter import limiter
from slowapi.middleware import SlowAPIMiddleware
from slowapi.errors import RateLimitExceeded

app = FastAPI()

# Setup logging
setup_logging()

# attaching limiter to app state for access in routes
app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)

# Include routes
app.include_router(predict.router)

@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    logger.error("Rate limit exceeded")

    return JSONResponse(
        status_code=429,
        content={
            "success": False,
            "data": None,
            "error": "Too many requests. Please try again later."
        },
    )

# Validation Error Override
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    logger.error(f"Validation error: {exc}")

    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "data": None,
            "error": "Invalid input format"
        },
    )


# Middleware Logging + Request ID + Latency
@app.middleware("http")
async def log_requests(request: Request, call_next):
    request_id = str(uuid.uuid4())
    start_time = time.time()

    logger.info(f"[{request_id}] Incoming request: {request.method} {request.url}")

    try:
        response = await call_next(request)
    except Exception as e:
        logger.error(f"[{request_id}] Unhandled error: {e}")
        raise e

    process_time = time.time() - start_time

    logger.info(
        f"[{request_id}] Completed in {process_time:.4f}s | Status: {response.status_code}"
    )

    return response


@app.get("/")
def home():
    logger.info("Home endpoint called")
    return {"message": "API is working"}
