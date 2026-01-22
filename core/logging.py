import logging
import sys
from logging import Logger, FileHandler


def setup_logger() -> Logger:
    logger = logging.getLogger("app")
    logger.setLevel(logging.INFO)

    handler = logging.StreamHandler(sys.stdout)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )
    handler.setFormatter(formatter)

    logger.addHandler(handler)
    # If you want to save the logs to a file, add the below handler
    # logger.addHandler(FileHandler("app.log"))
    logger.propagate = False

    return logger

logger = setup_logger()
