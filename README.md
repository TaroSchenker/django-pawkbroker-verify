# django-pawkbroker-verify

Reusable offline Django application from [PawkBroker](https://pawkbroker.com/) providing:

- **Django Validators** (`validate_jewelry_stamp`, `validate_silver_coin_id`, `make_bag_code_validator`, `make_watch_serial_validator`)
- **Zero-Credit-Link Template Tags** (`{% load pawkbroker_verify_tags %}`: `decode_jewelry_stamp`, `jewelry_stamp_badge`, `silver_coin_melt_card`, `decode_luxury_bag_code`, `decode_vintage_watch_serial`, `metal_melt_estimate`) — rendered widget HTML contains **zero `<a>` tags** and **zero outbound URLs**
- **100% Offline Caller-Supplied Spot Math** — makes zero network calls and bundles zero live commodity price feeds

## Quick Start

```python
# settings.py
INSTALLED_APPS = [
    ...,
    "django_pawkbroker_verify",
]
```

```django
{% load pawkbroker_verify_tags %}
{% jewelry_stamp_badge "14K 585" %}
{% silver_coin_melt_card "washington-quarter" 32.00 4 %}
```

## Reference Guides

- [Jewelry Stamp Decoder](https://pawkbroker.com/tools/jewelry-stamp-decoder)
- [Designer Bag Serial Number Lookup](https://pawkbroker.com/tools/designer-bag-serial-number-lookup)
- [Watch Serial Number Lookup](https://pawkbroker.com/tools/watch-serial-number-lookup)
- [Silver Coin Melt Value](https://pawkbroker.com/silver-coin-melt-value)

## Educational Disclaimer

Informational educational reference only; not an official authentication, formal appraisal, guaranteed offer, or legal/financial advice.

## License

MIT © 2026 Known by One, LLC ([pawkbroker.com](https://pawkbroker.com/))
