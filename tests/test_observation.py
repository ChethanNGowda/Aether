"""Tests for AETHER observation records."""

from datetime import datetime, timezone

import pytest

from aether.observation import Observation


def test_observation_stores_value_and_source() -> None:
    observation = Observation(value={"temperature": 22}, source="sensor")

    assert observation.value == {"temperature": 22}
    assert observation.source == "sensor"


def test_observation_defaults_to_timezone_aware_utc() -> None:
    observation = Observation(value="door opened", source="event")

    assert observation.observed_at.tzinfo is not None
    assert observation.observed_at.utcoffset().total_seconds() == 0


def test_observation_accepts_explicit_timestamp_and_metadata() -> None:
    timestamp = datetime(2026, 12, 23, tzinfo=timezone.utc)
    observation = Observation(
        value="door opened",
        source="event",
        observed_at=timestamp,
        metadata={"room": "lab"},
    )

    assert observation.observed_at == timestamp
    assert observation.metadata["room"] == "lab"


def test_metadata_is_copied_and_read_only() -> None:
    metadata = {"room": "lab"}
    observation = Observation(value="motion", source="camera", metadata=metadata)

    metadata["room"] = "office"

    assert observation.metadata["room"] == "lab"
    with pytest.raises(TypeError):
        observation.metadata["room"] = "office"


def test_source_must_not_be_empty() -> None:
    with pytest.raises(ValueError, match="source"):
        Observation(value="data", source=" ")


def test_timestamp_must_be_timezone_aware() -> None:
    with pytest.raises(ValueError, match="timezone-aware"):
        Observation(
            value="data",
            source="sensor",
            observed_at=datetime(2026, 12, 23),
        )


def test_metadata_must_be_a_mapping() -> None:
    with pytest.raises(TypeError, match="metadata"):
        Observation(value="data", source="sensor", metadata=["invalid"])
