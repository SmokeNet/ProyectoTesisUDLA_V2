"""Ejecutor de una lista blanca sin acceso a Docker, SSH ni sistema anfitrión."""

from __future__ import annotations

import json
from urllib.request import Request, urlopen


ALLOWED_ACTIONS = {"restore_controlled_site"}


class RemediationError(RuntimeError):
    pass


def execute(action: str, control_url: str, token: str, timeout_seconds: int = 5) -> dict[str, object]:
    if action not in ALLOWED_ACTIONS:
        raise RemediationError("action_not_allowed")
    request = Request(
        control_url,
        data=b"{}",
        headers={"Content-Type": "application/json", "X-Lab-Control-Key": token},
        method="POST",
    )
    try:
        with urlopen(request, timeout=timeout_seconds) as response:  # nosec B310: internal V2 control URL only
            if response.status != 200:
                raise RemediationError("control_response_not_ok")
            return json.loads(response.read().decode("utf-8"))
    except RemediationError:
        raise
    except Exception as exc:
        raise RemediationError("controlled_action_failed") from exc
