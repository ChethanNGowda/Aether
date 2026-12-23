"""Data structures for recording observations of an environment."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from types import MappingProxyType
from collections.abc import Mapping


@dataclass(frozen=True, slots=True)
class Observation:
    """A single piece of information collected from an environment.

    The value is intentionally generic so observations can represent text,
    measurements, events, or structured data from different environments.
    Metadata is copied and exposed as a read-only mapping.
    """

    value: object
    source: str
    observed_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
    metadata: Mapping[str, object] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.source, str) or not self.source.strip():
            raise ValueError("source must be a non-empty string")

        if not isinstance(self.observed_at, datetime):
            raise TypeError("observed_at must be a datetime")

        if (
            self.observed_at.tzinfo is None
            or self.observed_at.utcoffset() is None
        ):
            raise ValueError("observed_at must be timezone-aware")

        if not isinstance(self.metadata, Mapping):
            raise TypeError("metadata must be a mapping")

        object.__setattr__(
            self, "metadata", MappingProxyType(dict(self.metadata))
        )
