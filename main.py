import os

LINE = (
    "I promised my cat Miso at 6:12 we'd finish grieving my ex today; "
    "she's still pinning my pajama leg like a tiny furry bailiff with a no-jeans order."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
