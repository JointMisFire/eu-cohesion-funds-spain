"""Download the datasets listed in config/datasets.yaml into data/raw/.

Each file is saved with the download date in its name
(e.g. esif_2014_2020_finance_2026-07-07.csv) so repeated runs keep
snapshots instead of overwriting each other.
"""
import sys
from datetime import date
from pathlib import Path

import requests
import yaml

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = PROJECT_ROOT / "config" / "datasets.yaml"
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

TIMEOUT = 300  # seconds — these CSVs run into the hundreds of MB
CHUNK_SIZE = 1024 * 1024  # 1 MB per streamed chunk


def looks_like_csv_header(first_line: str) -> bool:
    """Reject responses that are clearly an HTML/error page, not a CSV."""
    stripped = first_line.strip()
    if not stripped or stripped.startswith("<"):
        return False
    return "," in stripped


def download_dataset(key: str, dataset: dict) -> None:
    url = dataset["url"]
    prefix = dataset["filename_prefix"]
    dest = RAW_DATA_DIR / f"{prefix}_{date.today().isoformat()}.csv"

    print(f"[{key}] downloading from {url}")
    response = requests.get(url, stream=True, timeout=TIMEOUT)
    response.raise_for_status()

    content_type = response.headers.get("Content-Type", "")
    if "csv" not in content_type.lower():
        raise ValueError(
            f"[{key}] unexpected Content-Type '{content_type}', expected CSV. "
            "The server may be returning an error page instead of the dataset."
        )

    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    bytes_written = 0
    header_checked = False
    with open(dest, "wb") as f:
        for chunk in response.iter_content(chunk_size=CHUNK_SIZE):
            if not chunk:
                continue
            if not header_checked:
                first_line = chunk.split(b"\n", 1)[0].decode("utf-8", errors="replace")
                if not looks_like_csv_header(first_line):
                    f.close()
                    dest.unlink(missing_ok=True)
                    raise ValueError(
                        f"[{key}] response does not look like a CSV header: "
                        f"{first_line[:200]!r}"
                    )
                header_checked = True
            f.write(chunk)
            bytes_written += len(chunk)

    size_mb = bytes_written / (1024 * 1024)
    print(f"[{key}] saved {dest.name} ({size_mb:.1f} MB)")


def main() -> None:
    with open(CONFIG_PATH, encoding="utf-8") as f:
        config = yaml.safe_load(f)

    for key, dataset in config["datasets"].items():
        try:
            download_dataset(key, dataset)
        except Exception as exc:
            print(f"[{key}] FAILED: {exc}", file=sys.stderr)
            raise


if __name__ == "__main__":
    main()
