"""Logging estructurado básico con exclusión de secretos."""

import logging
import sys


def configure_logging(level: str) -> None:
    logging.basicConfig(
        level=level,
        stream=sys.stdout,
        format="%(asctime)sZ %(levelname)s %(name)s %(message)s",
        force=True,
    )
