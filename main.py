import os

ENTRY = (
    "Grandma, I'm an AI trainer: I show a robot ten thousand cats, "
    "saying 'cat,' until it stops mistaking Grandpa for a sofa."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
