import pytest

from strawberry.extensions.tracing.opentelemetry import skip_exceptions


class DeniedError(Exception): ...


class SubDeniedError(DeniedError): ...


def test_skip_exceptions_skips_listed_types_and_subclasses():
    record = skip_exceptions(DeniedError, KeyError)

    assert record(DeniedError()) is False
    assert record(SubDeniedError()) is False
    assert record(KeyError("x")) is False
    assert record(ValueError("boom")) is True


def test_skip_exceptions_requires_at_least_one_type():
    with pytest.raises(ValueError, match="at least one exception type"):
        skip_exceptions()
