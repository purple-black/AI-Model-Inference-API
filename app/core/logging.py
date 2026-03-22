from loguru import logger
import sys


def setup_logging():
    # Remove default logger
    logger.remove()

    # Console logging (for development)
    logger.add(
        sys.stdout,
        format="<green>{time}</green> | <level>{level}</level> | <cyan>{message}</cyan>",
        level="INFO",
    )

    # File logging (persistent logs)
    logger.add(
        "app.log",
        rotation="1 MB",
        retention="7 days",
        compression="zip",
        level="INFO",
    )
