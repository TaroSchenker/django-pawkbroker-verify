"""Django form and model field validators for jewelry stamps, silver coin IDs, bag codes, and watch serials."""

from __future__ import annotations

from django.core.exceptions import ValidationError

from .core.bags import decode_bag_code
from .core.coins import SILVER_COINS
from .core.stamps import decode_stamp
from .core.watches import decode_watch_serial


def validate_jewelry_stamp(value: str) -> None:
    """Validate that a string parses as a recognized FTC jewelry fineness or coating stamp."""
    if not isinstance(value, str) or not value.strip():
        raise ValidationError("Enter a jewelry stamp such as 14K, 925, PT950, or 1/20 12K GF.")
    try:
        res = decode_stamp(value)
    except ValueError as exc:
        raise ValidationError(str(exc)) from exc
    if res["status"] != "decoded":
        raise ValidationError(f"Unrecognized jewelry stamp: {value!r}.")


def validate_silver_coin_id(value: str) -> None:
    """Validate that value is one of the 13 US statutory silver coin identifiers."""
    key = str(value).strip().lower()
    if key not in SILVER_COINS:
        raise ValidationError(
            f"Unknown US silver coin ID {value!r}. Expected one of: {', '.join(sorted(SILVER_COINS))}."
        )


def make_bag_code_validator(brand: str, shape: str = "none"):
    """Return a Django validator callable checking luxury bag date-code format for a specific brand."""

    def _validator(value: str) -> None:
        try:
            res = decode_bag_code(brand, str(value), shape=shape)
        except ValueError as exc:
            raise ValidationError(str(exc)) from exc
        if res["status"] != "read":
            raise ValidationError(res.get("message") or f"Unrecognized {brand} bag code.")

    return _validator


def make_watch_serial_validator(brand: str, place: str = "movement"):
    """Return a Django validator callable checking vintage watch serial format for Rolex, Omega, or Seiko."""

    def _validator(value: str) -> None:
        try:
            res = decode_watch_serial(brand, str(value), place=place)
        except ValueError as exc:
            raise ValidationError(str(exc)) from exc
        if res["status"] != "dated":
            raise ValidationError(res.get("message") or f"Unrecognized or undatable {brand} serial.")

    return _validator
