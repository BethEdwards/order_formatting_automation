import csv, os #File handling
from pathlib import Path #Modern file paths
from datetime import datetime #Date calculations

# Gets a timestamp
now = datetime.now()
time_now = now.strftime('%d%m%Y%H%M%S')

#Path for incoming CSV file
csv_path = "C:/Path/To/Orders.CSV"  # Placeholder for input file

#Path to store most recent CSV file as a backup
csv_temp = "C:/TempPath/To/Orders.CSV"  # Placeholder for temp file
    
# Adds timestamp to new file
new_file = "C:/Path/To/Orders" + time_now + '.txt'

# Open the CSV file in reading mode and the TXT file in writing mode
with open(csv_path, 'r') as recv_csv:
	with open(new_file, 'w', encoding='utf-8') as recv_txt:

	    # Read the CSV file and store in variable
	    content = recv_csv.read()

	    # Write the content into the TXT file
	    recv_txt.write(content)

# Check tmp file has been cleared
if os.path.exists(csv_temp):
	os.remove(csv_temp)

# Move the file to csv_temp
os.rename(csv_path, csv_temp)
