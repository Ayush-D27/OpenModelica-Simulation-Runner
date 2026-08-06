"""
Validation utilities for OpenModelica Runner.
"""

from typing import Tuple

MAX_TIME = 5


def validate_inputs(start_time: str, stop_time: str) -> Tuple[bool, str]:
    """
    Validate start and stop time inputs for the simulation.

    Rule: 0 <= start_time < stop_time < MAX_TIME

    Args:
        start_time: Simulation start time as entered by the user.
        stop_time: Simulation stop time as entered by the user.

    Returns:
        A tuple (is_valid, error_message). error_message is an
        empty string when is_valid is True.
    """
    try:
        start = int(start_time)
        stop = int(stop_time)
    except ValueError:
        return False, "Start Time and Stop Time must be integers."

    if start < 0:
        return False, "Start Time cannot be negative."

    if stop >= MAX_TIME:
        return False, f"Stop Time must be less than {MAX_TIME}."

    if start >= stop:
        return False, "Start Time must be less than Stop Time."

    return True, ""