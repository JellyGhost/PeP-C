from app import initialize
import sys


def main():
    try:
        initialize()
        return 0
    except Exception:
        return 1

if __name__ == "__main__":
    sys.exit(main())

main()