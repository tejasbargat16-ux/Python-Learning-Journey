import logging

logger = logging.getLogger("nexus")
logger.setLevel(logging.DEBUG)

console = logging.StreamHandler()
console.setLevel(logging.INFO)

file_handler = logging.FileHandler("debug.log")
file_handler.setLevel(logging.DEBUG)

fmt = logging.Formatter("%(levelname)s | %(message)s")
console.setFormatter(fmt)
file_handler.setFormatter(fmt)

logger.addHandler(console)
logger.addHandler(file_handler)

logger.debug("Sirf file mein")
logger.info("Terminal aur file dono mein")