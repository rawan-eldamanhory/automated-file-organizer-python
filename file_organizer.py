"""
Automated File Organizer
Organize files in a user-selected directory by type, date, both, or custom rules.
"""

import shutil
import json
import logging
from pathlib import Path
from datetime import datetime
from typing import Dict, Optional


class FileOrganizer:
    """Handles file organization logic"""

    def __init__(
        self,
        source_dir: Path,
        organize_by: str,
        config_path: str = "config.json"
    ):
        self.source_dir = source_dir
        self.organize_by = organize_by
        self.config = self.load_config(config_path)
        self.setup_logging()

        self.file_categories = {
            "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".ico", ".webp"],
            "Documents": [".pdf", ".doc", ".docx", ".txt", ".rtf", ".xls", ".xlsx", ".ppt", ".pptx"],
            "Videos": [".mp4", ".avi", ".mkv", ".mov", ".wmv"],
            "Audio": [".mp3", ".wav", ".flac", ".aac", ".ogg"],
            "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
            "Code": [".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".php"],
            "Executables": [".exe", ".msi", ".dmg", ".deb"],
        }

    # ---------------- CONFIG & LOGGING ---------------- #

    def load_config(self, path: str) -> Dict:
        try:
            with open(path, "r") as f:
                return json.load(f)
        except Exception:
            return {
                "log_level": "INFO",
                "dry_run": False,
                "ignore_extensions": [],
                "custom_rules": [],
            }

    def setup_logging(self):
        logging.basicConfig(
            level=getattr(logging, self.config.get("log_level", "INFO")),
            format="%(asctime)s - %(levelname)s - %(message)s",
            handlers=[logging.FileHandler("file_organizer.log"), logging.StreamHandler()],
        )
        self.logger = logging.getLogger(__name__)

    # ---------------- CATEGORY RESOLUTION ---------------- #

    def get_file_category(self, file_path: Path) -> Optional[str]:
        ext = file_path.suffix.lower()

        if ext in self.config.get("ignore_extensions", []):
            return None

        for category, extensions in self.file_categories.items():
            if ext in extensions:
                return category

        return "Others"

    def get_custom_rule_folder(self, file_path: Path) -> str:
        ext = file_path.suffix.lower()

        for rule in self.config.get("custom_rules", []):
            if ext in rule.get("extensions", []):
                return rule.get("folder_name")

        return "Others"

    def get_date_folder(self, file_path: Path) -> str:
        date = datetime.fromtimestamp(file_path.stat().st_mtime)
        return date.strftime("%Y-%m")

    # ---------------- MAIN ORGANIZER ---------------- #

    def organize_files(self):
        if not self.source_dir.exists():
            raise FileNotFoundError(f"Directory not found: {self.source_dir}")

        files = [f for f in self.source_dir.iterdir() if f.is_file()]
        if not files:
            print("No files to organize.")
            return

        moved, skipped = 0, 0

        for file in files:
            try:
                if self.organize_by == "custom":
                    category = self.get_custom_rule_folder(file)
                else:
                    category = self.get_file_category(file)

                if category is None:
                    skipped += 1
                    continue

                if self.organize_by == "date":
                    dest = self.source_dir / self.get_date_folder(file)

                elif self.organize_by == "both":
                    dest = self.source_dir / self.get_date_folder(file) / category

                else:  # type or custom
                    dest = self.source_dir / category

                dest.mkdir(parents=True, exist_ok=True)

                target = dest / file.name
                counter = 1
                while target.exists():
                    target = dest / f"{file.stem}_{counter}{file.suffix}"
                    counter += 1

                if self.config.get("dry_run"):
                    print(f"[DRY RUN] {file.name} → {dest}")
                else:
                    shutil.move(str(file), str(target))
                    print(f"✓ {file.name} → {dest.name}/")
                    moved += 1

            except Exception as e:
                self.logger.error(e)
                print(f"✗ Failed: {file.name}")

        print("\nDone.")
        print(f"Moved: {moved}")
        print(f"Skipped: {skipped}")


# ---------------- CLI ---------------- #

def ask_for_directory() -> Path:
    while True:
        path = Path(input("Enter folder path: ").strip('"'))
        if path.exists() and path.is_dir():
            return path
        print("Invalid folder.\n")


def ask_organize_mode() -> str:
    print("\nOrganize by:")
    print("1. Type")
    print("2. Date")
    print("3. Type + Date")
    print("4. Custom rules")

    return {"1": "type", "2": "date", "3": "both", "4": "custom"}[
        input("Select (1-4): ").strip()
    ]


def main():
    print("=" * 50)
    print("AUTOMATED FILE ORGANIZER")
    print("=" * 50)

    organizer = FileOrganizer(
        source_dir=ask_for_directory(),
        organize_by=ask_organize_mode(),
    )

    if input("\nProceed? (y/n): ").lower() == "y":
        organizer.organize_files()


if __name__ == "__main__":
    main()
