"""Utilities for the minimax rate toolkit."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("stat-toolkits-minimax")
except PackageNotFoundError:
    __version__ = "uninstalled"
