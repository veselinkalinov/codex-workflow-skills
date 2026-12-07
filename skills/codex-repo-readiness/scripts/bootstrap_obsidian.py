#!/usr/bin/env python3
"""Seed an Obsidian configuration in an explicitly selected repository root."""

import argparse
import sys
from pathlib import Path


def bootstrap(root: Path) -> str:
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise NotADirectoryError(root)

    config = root / ".obsidian"
    try:
        config.mkdir()
    except FileExistsError:
        if config.is_symlink() or config.resolve() != config or not config.is_dir():
            raise ValueError(f"Expected a regular local directory at {config}") from None
        return f"Preserved existing Obsidian config at {config}"

    try:
        with (config / "app.json").open("x", encoding="utf-8", newline="\n") as preferences:
            preferences.write("{}\n")
    except FileExistsError:
        return f"Preserved concurrently created Obsidian settings at {config}"
    return f"Created Obsidian config at {config}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo_root", type=Path)
    try:
        print(bootstrap(parser.parse_args().repo_root))
    except (OSError, ValueError) as error:
        sys.exit(str(error))
