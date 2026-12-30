from pathlib import Path
import argparse
import shutil


def organize_files(folder, execute=False):
    """Preview or organize regular files into folders by extension.

    By default this is a dry run. Pass execute=True to move files.
    Existing destinations are skipped to avoid overwriting data.
    """
    folder = Path(folder).expanduser().resolve()

    if not folder.is_dir():
        raise ValueError(f"Invalid directory: {folder}")

    for file in folder.iterdir():
        if not file.is_file() or file.is_symlink():
            continue

        extension = file.suffix.lower().lstrip(".")
        category = extension or "other"
        destination = folder / category / file.name

        if destination.exists():
            print(f"Skipped (destination exists): {file.name}")
            continue

        print(f"{file.name} -> {category}/")

        if execute:
            destination.parent.mkdir(exist_ok=True)
            shutil.move(str(file), str(destination))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Organize files by extension.")
    parser.add_argument("folder", help="Directory whose files should be organized")
    parser.add_argument("--execute", action="store_true", help="Actually move files; default is preview only")
    args = parser.parse_args()

    try:
        organize_files(args.folder, args.execute)
    except ValueError as error:
        parser.error(str(error))
