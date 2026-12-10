import os

JOKE = "At 1%, I texted 'love you, tell my charger I tried' and pressed send like signing a will."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
