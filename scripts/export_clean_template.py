#!/usr/bin/env python3
"""
Clean Template Exporter for Cortex Studio

Generates a standalone, sanitized, and bloat-free distributable zip archive
and template folder ready to be shared with new users.
"""

import os
import shutil
import zipfile
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DIST_DIR = PROJECT_ROOT.parent / "cortex-studio-dist"
ZIP_OUTPUT = PROJECT_ROOT.parent / "cortex-studio-template.zip"

# Strict ignore patterns for clean distribution
EXCLUDE_PATTERNS = {
    ".git",
    ".venv",
    ".idea",
    ".vscode",
    "archive",
    "Banking",
    "site-ref",
    "scratch",
    "system_history_archive",
    "__pycache__",
    "auth_state.json",
    ".env",
    "audit_knowledge_graph.db",
    "*.log",
    "*.pyc",
    "*.bak",
    "*.safetensors",
    "*.pth",
    "models",
    "installers",
}


def should_exclude(path: Path) -> bool:
    rel_path = path.relative_to(PROJECT_ROOT)
    for part in rel_path.parts:
        if part in EXCLUDE_PATTERNS:
            return True
        if part.endswith(".safetensors") or part.endswith(".pth") or part.endswith(".apk") or part.endswith(".png"):
            if "static" not in str(path) and "docs" not in str(path):
                return True
        if part.startswith("20260815_") or part == "LATEST_IG":
            return True
    return False


def export_clean_distribution():
    print("=" * 80)
    print("  CORTEX STUDIO - CLEAN TEMPLATE PACKAGING PIPELINE")
    print("=" * 80)
    print(f"Source Directory: {PROJECT_ROOT}")
    print(f"Target Zip:       {ZIP_OUTPUT}")

    # Remove existing zip if any
    if ZIP_OUTPUT.exists():
        ZIP_OUTPUT.unlink()

    included_files = 0
    total_bytes = 0

    with zipfile.ZipFile(ZIP_OUTPUT, "w", zipfile.ZIP_DEFLATED) as zip_file:
        for root, dirs, files in os.walk(PROJECT_ROOT):
            # Prune directory walk
            dirs[:] = [d for d in dirs if not should_exclude(Path(root) / d)]
            
            for file in files:
                file_path = Path(root) / file
                if should_exclude(file_path):
                    continue

                rel_path = file_path.relative_to(PROJECT_ROOT)
                zip_file.write(file_path, arcname=str(rel_path))
                included_files += 1
                total_bytes += file_path.stat().st_size

    size_mb = total_bytes / (1024 * 1024)
    zip_size_mb = ZIP_OUTPUT.stat().st_size / (1024 * 1024)

    print("\n" + "=" * 80)
    print("  PACKAGING SUMMARY")
    print("=" * 80)
    print(f"Total Files Packaged: {included_files}")
    print(f"Uncompressed Size:    {size_mb:.2f} MB")
    print(f"Compressed Zip Size:  {zip_size_mb:.2f} MB")
    print(f"Distribution Zip:     {ZIP_OUTPUT}")
    print("=" * 80)


if __name__ == "__main__":
    export_clean_distribution()
