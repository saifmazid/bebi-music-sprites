from pathlib import Path
import shutil

# Run this script inside the folder containing your loose .png sprites
source_dir = Path(__file__).resolve().parent

moved_count = 0
skipped_count = 0

for file_path in source_dir.iterdir():
    if not file_path.is_file():
        continue
    if file_path.name == "sort_sprites.py":
        continue
    if file_path.suffix.lower() != ".png":
        continue

    # Extract entity name before the first underscore, e.g., "hippo_body.png" -> "hippo"
    stem = file_path.stem
    if "_" not in stem:
        skipped_count += 1
        continue

    entity = stem.split("_")[0].lower()
    target_folder = source_dir / entity
    target_folder.mkdir(exist_ok=True)

    destination = target_folder / file_path.name
    if destination.exists():
        print(f"Skipped (already exists): {destination}")
        skipped_count += 1
        continue

    shutil.move(str(file_path), str(destination))
    moved_count += 1

print(f"Done! Moved {moved_count} PNG files. Skipped {skipped_count} files.")
