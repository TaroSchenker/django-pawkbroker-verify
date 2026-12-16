"""Django test suite for django-pawkbroker-verify."""

from __future__ import annotations

from django.core.exceptions import ValidationError
from django.template import Context, Template
from django.test import SimpleTestCase

from django_pawkbroker_verify.validators import (
    make_bag_code_validator,
    make_watch_serial_validator,
    validate_jewelry_stamp,
    validate_silver_coin_id,
)


class ValidatorTests(SimpleTestCase):
    def test_validate_jewelry_stamp_accepts_valid(self):
        validate_jewelry_stamp("14K 585")
        validate_jewelry_stamp("1/20 12K GF")
        validate_jewelry_stamp("PT950")
        validate_jewelry_stamp("925 STERLING")

    def test_validate_jewelry_stamp_rejects_invalid(self):
        with self.assertRaises(ValidationError):
            validate_jewelry_stamp("")
        with self.assertRaises(ValidationError):
            validate_jewelry_stamp("XYZ123")

    def test_validate_silver_coin_id(self):
        validate_silver_coin_id("washington-quarter")
        validate_silver_coin_id("kennedy-40")
        with self.assertRaises(ValidationError):
            validate_silver_coin_id("bitcoin")

    def test_bag_and_watch_validators(self):
        lv_val = make_bag_code_validator("louis-vuitton")
        lv_val("VI1925")
        with self.assertRaises(ValidationError):
            lv_val("BADCODE")

        rolex_val = make_watch_serial_validator("rolex")
        rolex_val("M123456")
        with self.assertRaises(ValidationError):
            rolex_val("7A2K9P1Q")  # post-2010 random serial is undatable


class TemplateTagTests(SimpleTestCase):
    def test_stamp_badge_renders_with_zero_links(self):
        tpl = Template('{% load pawkbroker_verify_tags %}{% jewelry_stamp_badge "14K 585" %}')
        html = tpl.render(Context({}))
        self.assertIn("14k gold", html)
        self.assertIn("Educational reference only", html)
        self.assertNotIn("<a", html.lower())
        self.assertNotIn("http://", html.lower())
        self.assertNotIn("https://", html.lower())

    def test_coin_melt_card_renders_with_zero_links(self):
        tpl = Template('{% load pawkbroker_verify_tags %}{% silver_coin_melt_card "washington-quarter" 31.1034768 4 %}')
        html = tpl.render(Context({}))
        self.assertIn("$22.50", html)
        self.assertIn("$15.75", html)
        self.assertIn("$19.13", html)
        self.assertIn("Educational reference only", html)
        self.assertNotIn("<a", html.lower())
        self.assertNotIn("http://", html.lower())
        self.assertNotIn("https://", html.lower())

    def test_simple_tags_bag_watch_and_metal(self):
        tpl = Template(
            '{% load pawkbroker_verify_tags %}'
            '{% decode_luxury_bag_code "hermes" "K" "none" as h %}'
            '{% decode_vintage_watch_serial "omega" "48123456" as o %}'
            '{% metal_melt_estimate 10 "14k" 3110.34768 "gram" as g %}'
            '{{ h.readings.1.headline }}|{{ o.readings.0.from }}|{{ g.melt_usd }}'
        )
        out = tpl.render(Context({})).strip()
        self.assertEqual(out, "2025|1985|585.0")
