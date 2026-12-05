import os

# One line, at most 280 characters, promoting Indonesia to the world.
LINE = "Sunrise over Bromo's sea of sand, satay smoke curling through Yogyakarta's night markets, coral gardens glowing under your kayak in Raja Ampat \u2014 book the ticket; Indonesia is waiting."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
