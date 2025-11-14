#!/usr/bin/env python3
"""
Simple CLI to add two numbers.

Usage:
    python add_two_numbers.py --a 2 --b 3
"""

import argparse
import sys


def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Add two numbers.")
    parser.add_argument("--a", required=True, type=float, help="First number")
    parser.add_argument("--b", required=True, type=float, help="Second number")
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    result = add(args.a, args.b)
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
