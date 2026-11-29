from typing import Any


def test_reference_display_is_kept(reference_display_bundle: dict[str, Any]) -> None:
    from src.fhiry import Fhiry

    df = Fhiry().process_bundle_dict(reference_display_bundle)

    assert df["subject.display"].tolist() == ["Amy V. Shaw"]
    assert "subject.display.display" not in df.columns
    assert df["code.coding.codes"].tolist() == ["15074-8"]


def test_mixed_display_column_keeps_scalars(mixed_display_bundle: dict[str, Any]) -> None:
    from src.fhiry import Fhiry

    df = Fhiry().process_bundle_dict(mixed_display_bundle)

    assert df["subject.display.display"].tolist() == ["Amy V. Shaw", "Peter Chalmers"]
    assert "subject.display" not in df.columns
