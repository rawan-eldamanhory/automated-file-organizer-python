# Automated File Organizer (Python)

A Python tool that automatically organizes files in any folder by **file type**, **modification date**, or **custom rules** defined in `config.json`. Supports **dry-run mode** for testing and can be **scheduled** using `scheduler.py`.

---

## Features

- Organize files by:
  - File type (images, documents, videos, audio, code, archives, executables, others)
  - Modification date (year-month)
  - Both type + date
  - Custom rules (defined in `config.json`)
- Ignore certain file extensions (`.tmp`, `.crdownload`, etc.)
- Dry-run mode to test organization without moving files
- Scheduler to automatically organize files at intervals (minutes, hours, or daily)
- Handles duplicate filenames automatically
- Logs all file operations in `file_organizer.log`

---

## Installation

1. Clone the repository
2. Install dependencies
```bash
pip install -r requirements.txt
```
---

## Usage
1. Run File Organizer
```bash
python file_organizer.py
```

Follow the prompts to select folder and organize mode.

2. Run Scheduler
```bash
python scheduler.py
```

Set up automatic organization using schedule options.

---

## Configuration

Edit config.json to customize behavior:
```bash
{
    "log_level": "INFO",
    "dry_run": false,
    "ignore_extensions": [
        ".tmp",
        ".crdownload",
        ".part"
    ],
    "custom_rules": [
        {
            "folder_name": "Design",
            "extensions": [".psd", ".ai", ".sketch", ".fig"]
        },
        {
            "folder_name": "Databases",
            "extensions": [".db", ".sql", ".sqlite"]
        },
        {
           "folder_name": "Spreadsheets",
           "extensions": [".xlsx", ".csv"]
       }
    ]
}
```
