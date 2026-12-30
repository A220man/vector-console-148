"""
Video generation skills for the Gemini API.

Provides CLI tools for generating and extending videos using Gemini models.
Video extensions support 3 to 10 seconds per turn.
"""

import argparse
import sys


def validate_video_duration(duration_str: str) -> str:
    """
    Validate that a video duration string is in the 3-10 second range.

    Args:
        duration_str: Duration string, e.g. "5s", "10s"

    Returns:
        The validated duration string

    Raises:
        ValueError: If duration is not in 3-10 second range
    """
    if not duration_str:
        return duration_str
    # Strip leading/trailing whitespace and the 's' suffix, then parse as integer
    num_str = duration_str.strip().rstrip("sS")
    try:
        val = int(num_str)
    except ValueError:
        raise ValueError(
            f"Invalid duration format: {duration_str!r}. Expected format: 'Ns' where N is an integer."
        )
    if val < 3 or val > 10:
        raise ValueError(
            f"Video extension supports 3 to 10 seconds maximum (got {duration_str})."
        )
    return duration_str


def generate_video(duration: str | None = None):
    """Generate a video with the given duration."""
    validated_duration = validate_video_duration(duration) if duration else duration
    # ... generate video logic
    print(f"Generating video with duration: {validated_duration}")


def extend_video(duration: str | None = None):
    """Extend an existing video with the given duration."""
    validated_duration = validate_video_duration(duration) if duration else duration
    # ... extend video logic
    print(f"Extending video with duration: {validated_duration}")


def main():
    parser = argparse.ArgumentParser(description="Video generation with Gemini API")
    parser.add_argument(
        "--generate",
        action="store_true",
        help="Generate a new video",
    )
    parser.add_argument(
        "--extend",
        action="store_true",
        help="Extend an existing video",
    )
    parser.add_argument(
        "--duration",
        type=str,
        default=None,
        help="Duration of the video extension (3s-10s per turn)",
    )
    args = parser.parse_args()

    if args.generate and args.extend:
        parser.error("--generate and --extend are mutually exclusive")
    elif args.generate:
        generate_video(args.duration)
    elif args.extend:
        extend_video(args.duration)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
