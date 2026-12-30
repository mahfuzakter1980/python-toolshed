#!/usr/bin/env python3
"""Generate a simple random password."""

import random
import string


def make_password(length=14):
    # choose characters for the password
    chars = string.ascii_letters + string.digits
    return "".join(random.choice(chars) for _ in range(length))


def main():
    # exmaple output
    password = make_password()
    print("Generated password:", password)
    print("Length:", len(password))


if __name__ == "__main__":
    main()
