import argparse
import logging
import sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
logger = logging.getLogger(__name__)

parser = argparse.ArgumentParser(description="File statistics tool")
parser.add_argument("filename", help="Path of the text file")
parser.add_argument("--lines", action="store_true", help="Show line count")
parser.add_argument("--words", action="store_true", help="Show word count")
args = parser.parse_args()

try:
    with open(args.filename, "r", encoding="utf-8") as f:
        text = f.read()
except FileNotFoundError:
    logger.error("File not found: %s", args.filename)
    sys.exit(1)

show_all = not (args.lines or args.words)  # koi flag nahi diya to dono dikhao

if args.lines or show_all:
    print(f"Lines: {len(text.splitlines())}")
if args.words or show_all:
    print(f"Words: {len(text.split())}")

logger.info("Stats generated for %s", args.filename)