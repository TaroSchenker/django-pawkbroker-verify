"""Template tags for django-pawkbroker-verify (zero frontend credit links, zero external URLs)."""

from __future__ import annotations

from django import template

from ..core.bags import decode_bag_code
from ..core.coins import coin_melt_quote, metal_melt_quote
from ..core.stamps import decode_stamp
from ..core.watches import decode_watch_serial

register = template.Library()


@register.simple_tag
def decode_jewelry_stamp(stamp_text: str):
    return decode_stamp(str(stamp_text))


@register.simple_tag
def decode_luxury_bag_code(brand: str, code: str, shape: str = "none"):
    return decode_bag_code(brand, str(code), shape=shape)


@register.simple_tag
def decode_vintage_watch_serial(brand: str, serial: str, place: str = "movement"):
    return decode_watch_serial(brand, str(serial), place=place)


@register.inclusion_tag("django_pawkbroker_verify/stamp_badge.html")
def jewelry_stamp_badge(stamp_text: str):
    return {"result": decode_stamp(str(stamp_text))}


@register.inclusion_tag("django_pawkbroker_verify/coin_melt_card.html")
def silver_coin_melt_card(coin_id: str, spot_usd_per_troy_oz: float, count: float = 1):
    quote = coin_melt_quote(coin_id=str(coin_id), spot_usd_per_troy_oz=float(spot_usd_per_troy_oz), count=float(count))
    return {"quote": quote}


@register.simple_tag
def metal_melt_estimate(weight: float, purity: str, spot_usd_per_troy_oz: float, unit: str = "gram"):
    return metal_melt_quote(
        weight=float(weight),
        purity=str(purity),
        spot_usd_per_troy_oz=float(spot_usd_per_troy_oz),
        unit=str(unit),
    )
