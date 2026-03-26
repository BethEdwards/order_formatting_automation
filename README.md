# Order Formatting Automation Script

## Overview
This Python script demonstrates automating the processing of incoming order CSV files. It creates a timestamped TXT copy of each order file, archives a daily CSV version, and maintains a temporary backup of the original. 

> **Note:** Input/output paths are placeholders. Actual order files are not included due to confidentiality. This script is intended to showcase Python automation skills.

---

## Skills Demonstrated
- File handling (`os`, `pathlib`, `csv`)  
- Timestamping and automated file naming (`datetime`)  
- Safe filename handling and sanitization  
- Creating archive folders and managing backups  
- Automation of repetitive IT tasks  
- Maintaining temporary files and overwriting logic safely  

---

## How it Works
1. Reads an incoming CSV file.  
2. Extracts the first line to use as part of a safe archive filename.  
3. Writes a timestamped TXT copy for further processing (Via the EDI system).  
4. Creates (or overwrites) a daily CSV archive file.  
5. Maintains a temporary backup of the original CSV file.  
6. Cleans up old temporary files before moving the new one.  

---

## Versions
- **v2 (current)**: Includes archive folder creation, filename sanitization, and cleaner structure. Original improvements focused on creating an archive for end-user reference.  
- **v1 (old version, in `old_versions/`)**: Basic timestamped copy and temp file handling.  

---

## Notes
 - The script uses **placeholder filenames** for demonstration. 
 - No sensitive data is included; actual order files should **not** be uploaded. 
 - Designed to showcase practical automation skills relevant to IT operations and Python scripting.