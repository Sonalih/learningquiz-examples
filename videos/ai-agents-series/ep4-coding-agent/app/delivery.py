"""Lunchbox London: when will my lunch arrive?

This is the version an AI coding agent wrote in a hurry. It has a bug.
"""
from datetime import timedelta

PREP = timedelta(hours=1)  # one hour to cook and deliver


def delivery_time(order_utc):
    """Return the delivery time to show the customer, as HH:MM London time."""
    eta = order_utc + PREP
    return eta.strftime("%I:%M")
