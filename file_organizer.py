"""
File Organizer - sort a messy folder into tidy sub-folders by file type.

Usage:
    python file_organizer.py "C:\\Users\\me\\Downloads"
    python file_organizer.py "C:\\Users\\me\\Downloads" --dry-run
"""

import shutil
import sys
from pathlib import Path

FOLDERS = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"},
    "Videos": {".mp4", ".mkv", ".mov", ".avi"},
    "Music": {".mp3", ".wav", ".flac", ".m4a"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".pptx", ".xlsx"},
    "Code": {".py", ".js", ".html", ".css", ".php", ".c", ".cpp", ".ino", ".json"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Installers": {".exe", ".msi", ".apk", ".dmg"},
}


def folder_for(suffix: str) -> str:
    suffix = suffix.lower()
    for name, suffixes in FOLDERS.items():
        if suffix in suffixes:
            return name
    return "Others"


def organize(folder: Path, dry_run: bool = False) -> None:
    if not folder.is_dir():
        raise SystemExit(f"Not a folder: {folder}")

    moved = 0
    for item in folder.iterdir():
        if not item.is_file():
            continue
        target_dir = folder / folder_for(item.suffix)
        target = target_dir / item.name
        if target.exists():
            target = target_dir / f"{item.stem}_1{item.suffix}"
        if dry_run:
            print(f"[dry-run] {item.name} -> {target_dir.name}/")
        else:
            target_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(target))
            print(f"{item.name} -> {target_dir.name}/")
        moved += 1
    print(f"\nDone. {moved} files organised.")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        raise SystemExit(__doc__)
    organize(Path(args[0]), dry_run="--dry-run" in sys.argv)
