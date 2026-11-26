# This Python script updates all folders to the current date and time
# except those in EXCEPTION_LIST.

from pathlib import Path
import os
import time

DRY_RUN = False  # Change to False when ready


def update_folder_timestamps(path_folder, exception_list):
    current_time = time.time()

    for item in path_folder.iterdir():
        if not item.is_dir():
            continue

        if item.name in exception_list:
            print(f"Skipping: {item}")
            continue

        print(f"Updating: {item}")

        if not DRY_RUN:
            os.utime(item, (current_time, current_time))


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    ROOT_DIR = Path(r"C:\Users\lorra\Downloads")
    EXCEPTION_LIST = {
        "MISC", "MISC_IMAGES", "SOFTWARE_INSTALLS"
    }
    update_folder_timestamps(ROOT_DIR, EXCEPTION_LIST)

