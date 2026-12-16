import argparse

parser = argparse.ArgumentParser(description="Greeting tool")
parser.add_argument("name", help="Aapka naam")
parser.add_argument("--times", type=int, default=1, help="Kitni baar greet kare")
parser.add_argument("--shout", action="store_true", help="CAPS mein print kare")

args = parser.parse_args()

message = f"Hello, {args.name}!"
if args.shout:
    message = message.upper()

for _ in range(args.times):
    print(message)