"""Monitor sintético HTTP para objetivos internos controlados."""

from __future__ import annotations

from dataclasses import asdict, dataclass
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


@dataclass(frozen=True)
class ObservationResult:
    status: str
    http_status: int | None
    response_ms: int | None
    content_ok: bool | None
    error_detail: str | None

    def as_dict(self) -> dict[str, object]:
        return asdict(self)


def observe(url: str, expected_text: str | None, timeout_ms: int) -> ObservationResult:
    """Ejecuta una observación HTTP sin emitir tráfico ofensivo."""
    start = time.perf_counter()
    request = Request(url, headers={"User-Agent": "ProyectoTesisV2-SyntheticMonitor/1.0"})
    try:
        with urlopen(request, timeout=timeout_ms / 1000) as response:  # nosec B310: target comes from controlled profile
            body = response.read(512_000).decode("utf-8", errors="replace")
            response_ms = round((time.perf_counter() - start) * 1000)
            content_ok = expected_text in body if expected_text else True
            status = "healthy" if 200 <= response.status < 400 and content_ok else "content_mismatch"
            return ObservationResult(status, response.status, response_ms, content_ok, None)
    except HTTPError as exc:
        return ObservationResult("http_error", exc.code, round((time.perf_counter() - start) * 1000), None, f"HTTP {exc.code}")
    except TimeoutError:
        return ObservationResult("timeout", None, timeout_ms, None, "timeout")
    except URLError as exc:
        return ObservationResult("network_error", None, round((time.perf_counter() - start) * 1000), None, exc.reason.__class__.__name__)
