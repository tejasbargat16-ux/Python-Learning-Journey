import logging

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)

logger.debug("Debug: ye file mein nahi jayega")
logger.info("Application started")
logger.warning("Disk space low")
logger.error("Could not connect to server")
logger.critical("System shutting down")

print("Logs saved in app.log")