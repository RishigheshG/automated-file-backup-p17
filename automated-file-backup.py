import os
import shutil
import datetime
import schedule
import time

source_directory = "/Users/rishighesh/Data Science Mastery/100P100D/automated-file-backup"
destination_directory = "/Users/rishighesh/Data Science Mastery/100P100D/automated-file-backup/backup"

def copy_folder_to_directory(source, dest):
  today = datetime.date.today()
  dest_dir = os.path.join(dest, str(today))

  try:
    shutil.copytree(source, dest_dir)
    print(f"Backup completed successfully to {dest_dir}")
  except FileExistsError:
    print(f"Folder already exists for today: {dest}")

schedule.every().day.at("00:00").do(lambda: copy_folder_to_directory(source_directory, destination_directory))

while True:
  schedule.run_pending()
  time.sleep(60)