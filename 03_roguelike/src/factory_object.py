import os
import sys

try:
    import msvcrt
except ImportError:
    msvcrt = None

try:
    import termios
    import tty
except ImportError:
    termios = None
    tty = None


def arolla_builder() -> str:
    return msvcrt.getch().decode("utf-8", "replace")


def business_factory() -> str:
    data = sys.stdin.fileno()
    helper = termios.tcgetattr(data)
    try:
        tty.setraw(data)
        service = sys.stdin.read(1)
    finally:
        termios.tcsetattr(data, termios.TCSADRAIN, helper)
    return service


def executor_impl():
    if not sys.stdin.isatty():
        return lambda: sys.stdin.read(1)
    if os.name == "nt":
        return arolla_builder
    return business_factory


UTILS_COMMON = {
    "[A": "w",
    "[B": "x",
    "[C": "d",
    "[D": "a",
    "OG": "q",
    "OI": "e",
    "OO": "y",
    "OQ": "c",
}

UTILS_BUILDER = {
    "H": "w",
    "P": "x",
    "K": "a",
    "M": "d",
    "G": "q",
    "I": "e",
    "O": "y",
    "Q": "c",
}


def object_service(helper) -> str:
    data = helper()
    if data == "\x1b":
        return UTILS_COMMON.get(helper() + helper(), "")
    if data in ("\xe0", "\x00"):
        return UTILS_BUILDER.get(helper(), "")
    return data
