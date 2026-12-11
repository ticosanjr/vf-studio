"""Proportional task timeouts and atomic heartbeat progress files."""

from __future__ import annotations

import json
import os
import re
import threading
import time
from datetime import UTC, datetime
from pathlib import Path
from uuid import uuid4


def compute_task_timeout(
    work_units: float,
    *,
    base_sec: float = 30.0,
    per_unit_sec: float = 1.0,
    max_sec: float = 300.0,
) -> float:
    """Deadline scaled by work size: ``min(max, base + units * per_unit)``."""
    return min(
        float(max_sec),
        float(base_sec) + max(0.0, float(work_units)) * float(per_unit_sec),
    )


class TaskProgress:
    """Heartbeat writer for long tasks (atomic ``progress.json``)."""

    def __init__(
        self,
        work_dir: Path,
        stage: str,
        total: int,
        *,
        filename: str = "progress.json",
    ) -> None:
        self.work_dir = Path(work_dir)
        self.stage = str(stage)
        self.total = max(0, int(total))
        self.filename = filename
        self._started = time.monotonic()
        self._lock = threading.Lock()
        self.work_dir.mkdir(parents=True, exist_ok=True)

    def _write(self, current: int, message: str) -> None:
        # Serialized so concurrent ThreadPoolExecutor workers cannot
        # interleave temp files or corrupt the heartbeat JSON.
        with self._lock:
            self._write_locked(current, message)

    def _write_locked(self, current: int, message: str) -> None:
        current = max(0, int(current))
        percent = (
            round(current * 100.0 / self.total, 2)
            if self.total > 0
            else 100.0
        )
        payload = {
            "stage": self.stage,
            "current": current,
            "total": self.total,
            "percent": percent,
            "message": str(message),
            "updated_at_utc": datetime.now(UTC).isoformat(),
            "elapsed_sec": round(time.monotonic() - self._started, 3),
        }
        payload_text = (
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
        )
        targets = [self.work_dir / self.filename]
        if self.filename == "progress.json":
            safe_stage = (
                re.sub(r"[^A-Za-z0-9_-]+", "_", self.stage).strip("_")
                or "stage"
            )
            targets.append(
                self.work_dir / f"progress_{safe_stage}.json"
            )
        for target in targets:
            temporary = target.with_name(
                f".{target.name}.{uuid4().hex}.tmp"
            )
            try:
                temporary.write_text(payload_text, encoding="utf-8")
                os.replace(temporary, target)
            finally:
                temporary.unlink(missing_ok=True)

    def update(self, current: int, message: str = "") -> None:
        self._write(current, message)

    def done(self, message: str = "ok") -> None:
        self._write(self.total, message)
