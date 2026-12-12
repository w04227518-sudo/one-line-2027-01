import os

LINE = (
    "I'm about 60% confident Bitcoin ends 2027 between $60,000 and $90,000, "
    "yet AI agents settle under 1% of their payments in BTC: "
    "humans will save in it, agents will spend stablecoins."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
