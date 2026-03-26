import csv, os  # File handling
from pathlib import Path  # Modern file paths
from datetime import datetime  # Date calculations

#Gets a timestamp
now = datetime.now()
time_now = now.strftime('%d%m%Y%H%M%S')

#Path for incoming CSV file
csv_path = "C:/Path/To/Orders.CSV"  # Placeholder for input file

#Path to store most recent CSV file as a backup
csv_temp = "C:/TempPath/To/Orders.CSV"  # Placeholder for temp file

#Folder to store archived copies for the daily files
archive_folder = "C:/Path/To/Archive"
os.makedirs(archive_folder, exist_ok=True)

#Determine new timestamped file
new_file = f"C:/Path/To/Orders{time_now}.txt"

#Read from CSV
with open(csv_path, 'r') as recv_csv:
    #Read first line (to extract file number)
    first_line = recv_csv.readline().strip()

    #Build archive filename using first line
    safe_first_line = "".join(c for c in first_line if c.isalnum() or c in ('-', '_'))  #Checks it's safe for filenames
    archive_file = os.path.join(archive_folder, f"{safe_first_line}.csv")

    #Reset pointer to beginning of file to copy everything
    recv_csv.seek(0)
    content = recv_csv.read()

#Write timestamped copy
with open(new_file, 'w', encoding='utf-8') as recv_txt:
    recv_txt.write(content)

#Create (or overwrite) archived daily file
with open(archive_file, 'w', encoding='utf-8') as archive_out:
    archive_out.write(content)

#Clear old temp file if it exists
if os.path.exists(csv_temp):
    os.remove(csv_temp)

#Move the original to temp
os.rename(csv_path, csv_temp)