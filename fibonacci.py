import sys
import os


def fibonacci(n: int) -> int:
    """
    calculates number in index n of fibonacci series and returns it
    """
    if n < 1:
        return 0
    if (n == 1) or (n == 2):
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: fibonacci.py <n>")
        return
    print(fibonacci(int(sys.argv[1])))


if __name__ == "__main__":
    main()
