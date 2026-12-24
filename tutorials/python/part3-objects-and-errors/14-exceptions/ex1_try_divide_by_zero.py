# Python tutorial, lesson 14: Exceptions: try, except, else, finally and raise
# Example 1, try this change: Divide by zero.
# Learn it step by step on https://learningquiz.in

# expect-error: this version stops with an error on purpose, so you can see the message.

class OutOfStock(Exception):
    pass


def to_number(text):
    try:
        value = int(text)
    except ValueError as err:
        print("not a number:", repr(text), "-", err)
        return None
    else:
        print("parsed", value)
        return value
    finally:
        print("done with", repr(text))


to_number("42")
print(1 / 0)

stock = {"tea": 2}
try:
    if stock["tea"] < 5:
        raise OutOfStock("only 2 tea left")
except OutOfStock as err:
    print("order failed:", err)

try:
    print(stock["jam"])
except KeyError as err:
    raise OutOfStock("no jam") from err
