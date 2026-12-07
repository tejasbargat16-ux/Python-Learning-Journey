import logging

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(name)s | %(levelname)s | %(message)s")


def divide(a, b):
    logger.info("Dividing %s by %s", a, b)
    return a / b


divide(10, 2)