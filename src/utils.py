from __future__ import annotations

from pathlib import Path
from typing import Iterable, Optional
import time
import shutil
import zipfile

import requests


ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
FINAL_DIR = DATA_DIR / "final"


DEFAULT_HEADERS = {
    "User-Agent": "AI-EMBA-Oil-Dataset/0.1 (+teaching-dataset-builder)",
}


def ensure_dir(path: Path) -> Path:
    path.mkdir(parents=True, exist_ok=True)
    return path


def download_file(
    url: str,
    destination: Path,
    timeout: int = 120,
    retries: int = 3,
    skip_if_exists: bool = True,
) -> Path:
    ensure_dir(destination.parent)
    if skip_if_exists and destination.exists() and destination.stat().st_size > 0:
        return destination

    last_error: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            response = requests.get(url, headers=DEFAULT_HEADERS, timeout=timeout, stream=True)
            response.raise_for_status()

            with destination.open("wb") as handle:
                for chunk in response.iter_content(chunk_size=1024 * 128):
                    if chunk:
                        handle.write(chunk)

            return destination
        except Exception as exc:
            last_error = exc
            if attempt == retries:
                break
            time.sleep(min(2 * attempt, 10))

    raise last_error  # type: ignore[misc]


def download_text(
    url: str,
    destination: Path,
    timeout: int = 120,
    retries: int = 3,
    skip_if_exists: bool = True,
) -> Path:
    ensure_dir(destination.parent)
    if skip_if_exists and destination.exists() and destination.stat().st_size > 0:
        return destination

    last_error: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            response = requests.get(url, headers=DEFAULT_HEADERS, timeout=timeout)
            response.raise_for_status()
            destination.write_text(response.text, encoding="utf-8")
            return destination
        except Exception as exc:
            last_error = exc
            if attempt == retries:
                break
            time.sleep(min(2 * attempt, 10))

    raise last_error  # type: ignore[misc]


def extract_zip(zip_path: Path, destination_dir: Path) -> Path:
    ensure_dir(destination_dir)
    with zipfile.ZipFile(zip_path, "r") as archive:
        archive.extractall(destination_dir)
    return destination_dir


def copy_file(source: Path, destination: Path) -> Path:
    ensure_dir(destination.parent)
    shutil.copy2(source, destination)
    return destination


def find_first_file(directory: Path, patterns: Iterable[str]) -> Optional[Path]:
    for pattern in patterns:
        matches = sorted(directory.glob(pattern))
        if matches:
            return matches[0]
    return None
