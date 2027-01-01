import time

import pytest


@pytest.fixture(autouse=True)
def timezone_east_of_berlin(monkeypatch):
    """
    Dates in the CSV files must not depend on the time zone of the computer
    """

    if not hasattr(time, "tzset"):
        yield
        return

    with monkeypatch.context() as context:
        context.setenv("TZ", "Asia/Kolkata")
        time.tzset()
        yield

    time.tzset()
