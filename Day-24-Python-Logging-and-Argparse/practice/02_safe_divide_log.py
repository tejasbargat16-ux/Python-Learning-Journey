import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
logger = logging.getLogger(__name__)


def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        logger.exception("Cannot divide %s by %s", a, b)
        return None
    logger.info("%s / %s = %s", a, b, result)
    return result


print(safe_divide(10, 2))
print(safe_divide(5, 0))