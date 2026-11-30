import sys


def main():
    for line in sys.stdin:
        if not line.strip():
            continue  # Skip empty lines
        try:
            a, b = map(int, line.strip().split())
            print(abs(a - b))
        except ValueError:
            continue  # Skip lines that do not contain exactly two integers


if __name__ == "__main__":
    main()