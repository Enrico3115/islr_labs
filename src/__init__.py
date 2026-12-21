"""Reusable helper modules for the ISLR Labs project."""

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .download_data import download_islr_datasets

__all__ = ["download_islr_datasets"]


def __getattr__(name: str) -> Any:
    if name == "download_islr_datasets":
        from .download_data import download_islr_datasets

        return download_islr_datasets
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
