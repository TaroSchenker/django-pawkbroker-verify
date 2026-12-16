#!/usr/bin/env python3
"""Standalone Django test runner for django-pawkbroker-verify."""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tests"))

import django
from django.conf import settings
from django.test.utils import get_runner


def main() -> int:
    if not settings.configured:
        settings.configure(
            SECRET_KEY="test-only-pawkbroker-verify-key",
            INSTALLED_APPS=[
                "django.contrib.contenttypes",
                "django_pawkbroker_verify",
            ],
            TEMPLATES=[
                {
                    "BACKEND": "django.template.backends.django.DjangoTemplates",
                    "APP_DIRS": True,
                }
            ],
            DATABASES={"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}},
            USE_TZ=True,
        )
    django.setup()
    TestRunner = get_runner(settings)
    runner = TestRunner(verbosity=2)
    failures = runner.run_tests(["test_django_app"])
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
