# SPDX-License-Identifier: BSD-2-Clause
"""Bounds for a fictional u32 field format, not a live memory validator."""

MAXIMUM = (1 << 32) - 1


def range_allowed(total: int, offset: int, count: int) -> bool:
    """Reject invalid field types/ranges; accept empty ranges at total."""
    values = (total, offset, count)
    if any(
        type(value) is not int or not 0 <= value <= MAXIMUM
        for value in values
    ):
        raise ValueError("fields must be unsigned 32-bit integers")
    return offset <= total and count <= total - offset
