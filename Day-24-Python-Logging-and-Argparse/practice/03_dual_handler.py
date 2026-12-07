import logging

logger = logging.getLogger("nexus")
logger.setLevel(logging.DEBUG)  # logger sabse low level pe rakho

console = logging.StreamHandler()
console.setLevel(logging.WARNING)

file_handler = logging.FileHandler("full.log")
file_handler.setLevel(logging.DEBUG)

console.setFormatter(logging.Formatter("%(levelname)s | %(message)s"))
file_handler.setFormatter(
    logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
)

logger.addHandler(console)
logger.addHandler(file_handler)

logger.debug("Loading config")
logger.info("Server started")
logger.warning("Battery low")
logger.error("Database unreachable")