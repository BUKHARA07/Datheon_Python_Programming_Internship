# 1. Create 'organizer.py'.
# 2. Define an extension mapping dictionary: {'.pdf': 'Documents', '.jpg': 'Images', '.png': 'Images', '.zip': 'Archives'}.
# 3. Use os.scandir() and shutil.move() to relocate files.
# 4. Implement try-except blocks to catch FileExistsError or PermissionError.
# 5. Print a formatted execution summary showing total files relocated.

import os
import shutil
import sys
from pathlib import Path

EXTENSION_MAP: dict[str, str] = {
    ".pdf": "Documents",
    ".jpg": "Images",
    ".png": "Images",
    ".zip": "Archives",
}


def organize_directory(target_dir: Path) -> dict[str, int]:
    """Relocate files in target_dir into category folders based on extension."""
    counts: dict[str, int] = {folder: 0 for folder in set(EXTENSION_MAP.values())}
    skipped = 0

    with os.scandir(target_dir) as entries:
        for entry in entries:
            if not entry.is_file():
                continue

            ext = Path(entry.name).suffix.lower()
            folder_name = EXTENSION_MAP.get(ext)
            if not folder_name:
                continue

            dest_dir = target_dir / folder_name
            dest_dir.mkdir(exist_ok=True)
            dest_path = dest_dir / entry.name

            try:
                if dest_path.exists():
                    raise FileExistsError(f"Destination already exists: {dest_path}")
                shutil.move(entry.path, str(dest_path))
                counts[folder_name] += 1
            except (FileExistsError, PermissionError) as exc:
                print(f"Skipped '{entry.name}': {exc}")
                skipped += 1

    counts["Skipped"] = skipped
    return counts


def print_summary(target_dir: Path, counts: dict[str, int]) -> None:
    """Print a formatted execution summary."""
    skipped = counts.pop("Skipped", 0)
    total_relocated = sum(counts.values())

    print(f"\nExecution Summary for: {target_dir}")
    print("-" * 40)
    for folder, count in sorted(counts.items()):
        print(f"  {folder:<15} : {count} file(s)")
    print("-" * 40)
    print(f"Total files relocated: {total_relocated}")
    if skipped:
        print(f"Total files skipped:   {skipped}")


def main() -> None:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent
    if not target.is_dir():
        print(f"Error: '{target}' is not a valid directory.")
        sys.exit(1)

    counts = organize_directory(target)
    print_summary(target, counts)


if __name__ == "__main__":
    main()
