from pathlib import Path
import shutil

source_dir = Path(__file__).resolve().parent

moved_count = 0
skipped_count = 0

for file_path in source_dir.iterdir():
    if not file_path.is_file():
        continue
    if file_path.name == "sort_assets.py":
        continue
    if file_path.suffix.lower() not in {".png", ".svg"}:
        continue

    stem = file_path.stem.lower()
    if "_" not in stem:
        skipped_count += 1
        continue

    parts = stem.split("_")
    first = parts[0]

    # Route shared backgrounds or cards into dedicated subfolders
    if first == "bg":
        folder_name = "backgrounds"
    elif first == "card" and len(parts) > 1:
        folder_name = f"cards/{parts[1]}"
    else:
        folder_name = first

    target_folder = source_dir / folder_name
    target_folder.mkdir(parents=True, exist_ok=True)

    destination = target_folder / file_path.name
    if destination.exists():
        print(f"Skipped (already exists): {destination}")
        skipped_count += 1
        continue

    shutil.move(str(file_path), str(destination))
    moved_count += 1

print(f"Done! Moved {moved_count} files (.png/.svg). Skipped {skipped_count} files.")
