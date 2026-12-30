"""Tests for video duration cap enforcement."""
import pytest
from generate_video import validate_video_duration


def test_valid_durations():
    """Valid durations (3-10 seconds) should pass."""
    for dur in ["3s", "5s", "10s"]:
        result = validate_video_duration(dur)
        assert result == dur


def test_invalid_durations_too_short():
    """Durations below 3 seconds should raise ValueError."""
    for dur in ["1s", "2s"]:
        with pytest.raises(ValueError, match=f"Video extension supports 3 to 10 seconds maximum.*{dur}"):
            validate_video_duration(dur)


def test_invalid_durations_too_long():
    """Durations above 10 seconds should raise ValueError."""
    for dur in ["11s", "15s", "20s"]:
        with pytest.raises(ValueError, match="Video extension supports 3 to 10 seconds maximum"):
            validate_video_duration(dur)


def test_case_insensitive_s():
    """Both 's' and 'S' suffix should be accepted."""
    for dur in ["3S", "10S"]:
        result = validate_video_duration(dur)
        assert result == dur


def test_empty_string_accepted():
    """Empty string should be accepted (no duration means no validation)."""
    result = validate_video_duration("")
    assert result == ""

def test_whitespace_handling():
    """Whitespace in duration string should be handled gracefully."""
    # Leading/trailing whitespace should be accepted and original returned
    result = validate_video_duration(" 5s ")
    assert result == " 5s "  # Original string returned as-is
    # Only whitespace should be rejected
    with pytest.raises(ValueError, match="Invalid duration format"):
        validate_video_duration("   ")
