"""Console entry point for SE Illumination Kit."""

import argparse

from se_illumination_kit._version import __version__

__all__ = ["main"]


def main() -> None:
    """Show command help or the package version."""
    parser = argparse.ArgumentParser(
        prog="se-illumination-kit",
        description=(
            "SE Illumination Kit is a toolkit in development for building "
            "interactive investigations of structural relationships, evidence, "
            "assumptions, and change."
        ),
        allow_abbrev=False,
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )
    parser.parse_args()
    parser.print_help()
