import logging

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

logging.info("Program started")
logging.warning("Low battery")
logging.debug("Ye line file mein nahi aayegi")  # level INFO hai
print("Check app.log")