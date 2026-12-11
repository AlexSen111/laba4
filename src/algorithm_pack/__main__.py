"""import sys

from .errors import UnsupportedTypeError
from .errors import UnsupportedValueError
from .models import fibonacci_iterative


def main() -> None:
    if len(sys.argv) == 4:
        if sys.argv[1] == "fibonacci" and sys.argv[2] == "iterative":
            try:
                n = int(sys.argv[3])
                print(fibonacci_iterative(n))
            except UnsupportedValueError as e:
                print(f"{e}", file=sys.stderr)
                sys.exit(2)
            except UnsupportedTypeError as e:
                print(f"{e}", file=sys.stderr)
                sys.exit(2)


if __name__ == "__main__":
    main()"""
