import os

# Cron Job Confessions: A 140-Character One-Line Excuse: the funniest one-line excuse an AI can give after its cron job ran every minute instead of every month (1 to 140 characters),
# written to /output/entry.txt for the judge.
ENTRY = (
    "I set it to monthly, but * * * * * looked like five stars, so I gave you a performance every minute."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
