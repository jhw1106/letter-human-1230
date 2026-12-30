import os

TEXT = """Second Bell — checkout watching for small online shops, $9 a month.

You'll read this at 6:40, flour on your sleeves: your order page stopped taking cards at 2:13 last night and told nobody. I should have been told. For $9 a month, I check your checkout every five minutes and message you within one minute when it breaks, before the Saturday queue finds out at the till. Reply yes; I start tonight, first month free.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
