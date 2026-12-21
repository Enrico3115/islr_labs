"""Download and extract the official ISLR CSV datasets from statlearning.com."""

from __future__ import annotations

import argparse
import io
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import Request, urlopen
import zipfile

RESOURCES_URL = "https://www.statlearning.com/resources-python"
DEFAULT_DATA_DIR = Path(__file__).resolve().parent.parent / "data"
USER_AGENT = "Mozilla/5.0 (compatible; ISLR-Labs-Downloader/1.0)"


class _LinkExtractor(HTMLParser):
    """Minimal HTML parser that collects (href, link_text) pairs from <a> tags."""

    def __init__(self) -> None:
        super().__init__()
        self.links: list[tuple[str, str]] = []
        self._current_href: str | None = None
        self._text_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "a":
            href = dict(attrs).get("href")
            if href:
                self._current_href = href
                self._text_parts = []

    def handle_data(self, data: str) -> None:
        if self._current_href is not None:
            self._text_parts.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "a" and self._current_href is not None:
            text = " ".join("".join(self._text_parts).split())
            self.links.append((self._current_href, text))
            self._current_href = None
            self._text_parts = []


def _fetch_bytes(url: str, timeout: int = 30) -> bytes:
    """Download raw bytes from a URL with a standard User-Agent header."""
    request = Request(url, headers={"User-Agent": USER_AGENT})
    with urlopen(request, timeout=timeout) as response:
        return response.read()


def find_csv_zip_url(
    resources_url: str = RESOURCES_URL,
    timeout: int = 30,
) -> str:
    """Parse the ISLR Python resources page and return the all-CSVs ZIP URL."""
    html = _fetch_bytes(resources_url, timeout=timeout).decode("utf-8", errors="ignore")
    parser = _LinkExtractor()
    parser.feed(html)

    for href, text in parser.links:
        full_url = urljoin(resources_url, href)
        combined = f"{text} {full_url}".lower()
        if full_url.lower().endswith(".zip") and "csv" in combined:
            return full_url

    raise RuntimeError(
        f"Could not find a CSV ZIP download link on {resources_url}."
    )


def download_islr_datasets(
    data_dir: str | Path | None = None,
    resources_url: str = RESOURCES_URL,
    *,
    csv_only: bool = True,
    overwrite: bool = True,
    timeout: int = 30,
) -> list[Path]:
    """Download the ISLR CSV ZIP archive and extract its files into ``data_dir``.

    Parameters
    ----------
    data_dir:
        Destination directory for the extracted datasets. Defaults to the
        repository's ``data/`` directory.
    resources_url:
        URL of the ISLR Python resources page containing the ZIP link.
    csv_only:
        If ``True`` (default), extract only ``.csv`` files. If ``False``,
        extract all non-hidden dataset files in the archive (e.g., ``Auto.data``).
    overwrite:
        If ``True`` (default), overwrite existing files with the same name.
    timeout:
        HTTP request timeout in seconds.

    Returns
    -------
    list[Path]
        Sorted list of paths to the dataset files in ``data_dir``.
    """
    target_dir = Path(data_dir) if data_dir is not None else DEFAULT_DATA_DIR
    target_dir.mkdir(parents=True, exist_ok=True)

    zip_url = find_csv_zip_url(resources_url=resources_url, timeout=timeout)
    print(f"Downloading datasets archive from: {zip_url}")
    zip_bytes = _fetch_bytes(zip_url, timeout=timeout)

    extracted_files: list[Path] = []
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as archive:
        for member in archive.infolist():
            if member.is_dir():
                continue

            member_path = Path(member.filename)
            if "__MACOSX" in member_path.parts:
                continue

            filename = member_path.name
            if not filename or filename.startswith("."):
                continue

            if csv_only and member_path.suffix.lower() != ".csv":
                continue

            destination = target_dir / filename
            if overwrite or not destination.exists():
                with archive.open(member) as src_file, destination.open("wb") as dst_file:
                    dst_file.write(src_file.read())

            extracted_files.append(destination)

    extracted_files.sort()
    print(f"Extracted {len(extracted_files)} dataset files into: {target_dir}")
    return extracted_files


def main() -> None:
    """CLI entry point for downloading ISLR datasets."""
    parser = argparse.ArgumentParser(
        description="Download and extract the official ISLR CSV datasets."
    )
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=DEFAULT_DATA_DIR,
        help="Destination directory for extracted files (default: ./data).",
    )
    parser.add_argument(
        "--include-non-csv",
        action="store_true",
        help="Also extract non-CSV data files included in the archive (e.g., Auto.data).",
    )
    parser.add_argument(
        "--no-overwrite",
        action="store_true",
        help="Keep existing files instead of overwriting them.",
    )
    args = parser.parse_args()

    download_islr_datasets(
        data_dir=args.data_dir,
        csv_only=not args.include_non_csv,
        overwrite=not args.no_overwrite,
    )


if __name__ == "__main__":
    main()
