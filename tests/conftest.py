"""
Dummy conftest.py for fhiry.

If you don't know what this is for, just leave it empty.
Read more about conftest.py under:
- https://docs.pytest.org/en/stable/fixture.html
- https://docs.pytest.org/en/stable/writing_plugins.html
"""

from typing import Any

import pytest


def _observation(obs_id: str, subject_display: Any) -> dict[str, Any]:
    return {
        "resource": {
            "resourceType": "Observation",
            "id": obs_id,
            "status": "final",
            "code": {"coding": [{"system": "http://loinc.org", "code": "15074-8", "display": "Glucose"}]},
            "subject": {"reference": "Patient/p1", "display": subject_display},
        }
    }


@pytest.fixture
def reference_display_bundle() -> dict[str, Any]:
    """Bundle whose subject.display is a plain string in every row."""
    return {"resourceType": "Bundle", "type": "collection", "entry": [_observation("o1", "Amy V. Shaw")]}


@pytest.fixture
def mixed_display_bundle() -> dict[str, Any]:
    """Bundle whose subject.display column holds a string in one row and a list in another."""
    return {
        "resourceType": "Bundle",
        "type": "collection",
        "entry": [
            _observation("o1", "Amy V. Shaw"),
            _observation("o2", [{"display": "Peter Chalmers"}]),
        ],
    }
