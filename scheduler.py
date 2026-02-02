"""
Scheduler for Automated File Organizer
Runs the file organizer at specified intervals using the schedule library
"""

import schedule
import time
from datetime import datetime
from pathlib import Path
from file_organizer import FileOrganizer, ask_for_directory, ask_organize_mode

SOURCE_DIR: Path | None = None
ORGANIZE_BY: str | None = None

def run_organizer():
    """Function to run the file organizer"""
    print(f"\n{'='*50}")
    print(f"Running scheduled organization at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*50}\n")

    organizer = FileOrganizer(
        source_dir=SOURCE_DIR,
        organize_by=ORGANIZE_BY
    )
    organizer.organize_files()


def main():
    global SOURCE_DIR, ORGANIZE_BY

    print("=" * 50)
    print("    FILE ORGANIZER SCHEDULER")
    print("=" * 50)

    print("\n--- Organization Setup ---")
    SOURCE_DIR = ask_for_directory()
    ORGANIZE_BY = ask_organize_mode()
    
    print("\n--- Schedule Setup ---")
    print("1. Every 5 minutes (for testing)")
    print("2. Every hour")
    print("3. Every day at 9:00 AM")
    print("4. Every day at specific time")
    print("5. Custom interval in minutes")
    print()
    
    choice = input("Select schedule option (1-5): ")
    
    if choice == "1":
        schedule.every(5).minutes.do(run_organizer)
        print("\n✓ Scheduler set to run every 5 minutes")
    elif choice == "2":
        schedule.every(1).hours.do(run_organizer)
        print("\n✓ Scheduler set to run every hour")
    elif choice == "3":
        schedule.every().day.at("09:00").do(run_organizer)
        print("\n✓ Scheduler set to run every day at 9:00 AM")
    elif choice == "4":
        time_input = input("Enter time (HH:MM format, e.g., 14:30): ")
        try:
            schedule.every().day.at(time_input).do(run_organizer)
            print(f"\n✓ Scheduler set to run every day at {time_input}")
        except Exception as e:
            print(f"Invalid time format. Error: {e}")
            return
    elif choice == "5":
        try:
            minutes = int(input("Enter interval in minutes: "))
            schedule.every(minutes).minutes.do(run_organizer)
            print(f"\n✓ Scheduler set to run every {minutes} minutes")
        except ValueError:
            print("Invalid input. Please enter a number.")
            return
    else:
        print("Invalid choice.")
        return
    
    # Run once immediately if user wants
    run_now = input("\nRun organization immediately? (y/n): ").lower()
    if run_now == 'y':
        run_organizer()
    
    print("\n" + "="*50)
    print("Scheduler is now running...")
    print("Press Ctrl+C to stop")
    print("="*50 + "\n")
    
    # Keep the scheduler running
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\nScheduler stopped by user.")


if __name__ == "__main__":
    # Check if schedule is installed
    try:
        import schedule
    except ImportError:
        print("Error: 'schedule' library not found.")
        print("Please install it using: pip install schedule")
        print("Or run: pip install -r requirements.txt")
        exit(1)
    
    main()
