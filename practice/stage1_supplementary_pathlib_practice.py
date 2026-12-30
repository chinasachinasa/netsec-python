
from pathlib import Path


# ==========================================
# 1. DEFINE THE MAIN PROJECT DIRECTORY
# ==========================================

# __file__ identifies this Python script.
# resolve() gets its absolute path.
# parent identifies the directory containing the script.

project_folder = Path(__file__).resolve().parent.parent

print("Project folder:", project_folder)
print("Path type:", type(project_folder))


# ==========================================
# 2. DEFINE THE PROJECT SUBDIRECTORIES
# ==========================================

# The / operator builds paths inside the project folder.
# These statements define paths but do not create directories.

log_folder = project_folder / "logs"
reports_folder = project_folder / "reports"
backups_folder = project_folder / "backups"


# ==========================================
# 3. CREATE THE PROJECT DIRECTORIES
# ==========================================

# parents=True creates missing parent directories.
# exist_ok=True prevents an error if a directory already exists.

log_folder.mkdir(parents=True, exist_ok=True)
reports_folder.mkdir(parents=True, exist_ok=True)
backups_folder.mkdir(parents=True, exist_ok=True)

print("\n--- Directory Verification ---")

print("Logs folder:", log_folder.is_dir())
print("Reports folder:", reports_folder.is_dir())
print("Backups folder:", backups_folder.is_dir())


# ==========================================
# 4. CREATE THE FIREWALL LOG FILE
# ==========================================

log_file = log_folder / "firewall.log"

# Create the initial message only if the file does not exist.
if not log_file.exists():
    log_file.write_text("Firewall monitoring started.\n")
    print("\nFirewall log file created.")
else:
    print("\nFirewall log file already exists.")


# ==========================================
# 5. CHECK THE FIREWALL LOG FILE
# ==========================================

if log_file.is_file():
    print("Verified: firewall.log is a file.")
else:
    print("Error: firewall.log is not a file.")


# ==========================================
# 6. APPEND A NEW FIREWALL EVENT
# ==========================================

# Append mode adds information without deleting existing content.
with log_file.open("a") as file:
    file.write("Suspicious login detected.\n")

print("New firewall event added.")


# ==========================================
# 7. READ THE FIREWALL LOG FILE
# ==========================================

log_contents = log_file.read_text()

print("\n--- Firewall Log Contents ---")
print(log_contents)


# ==========================================
# 8. EXTRACT FIREWALL FILE INFORMATION
# ==========================================

print("--- Firewall File Information ---")

print("Full filename:", log_file.name)
print("Filename without extension:", log_file.stem)
print("File extension:", log_file.suffix)
print("Parent directory:", log_file.parent)
print("Project directory:", log_file.parent.parent)


# ==========================================
# 9. CREATE A SECURITY REPORT FILE PATH
# ==========================================

report_file = reports_folder / "security_report.txt"

print("\n--- Security Report File Information ---")

print("Full filename:", report_file.name)
print("Filename without extension:", report_file.stem)
print("File extension:", report_file.suffix)
print("Parent directory:", report_file.parent)


# ==========================================
# 10. VERIFY ALL PROJECT DIRECTORIES
# ==========================================

print("\n--- Final Directory Checks ---")

print("Logs directory exists:", log_folder.exists())
print("Reports directory exists:", reports_folder.exists())
print("Backups directory exists:", backups_folder.exists())


# ==========================================
# 11. CREATE AND WRITE A SECURITY REPORT
# ==========================================

# write_text() creates the file if necessary.
# If the file already exists, its previous contents are overwritten.

report_file.write_text(
    "NETWORK SECURITY REPORT\n"
    "=======================\n"
    "Device: Router R1\n"
    "Status: Online\n"
    "Security event: Suspicious login detected\n"
)

print("\nSecurity report created.")


# ==========================================
# 12. READ THE SECURITY REPORT
# ==========================================

report_contents = report_file.read_text()

print("\n--- Security Report ---")
print(report_contents)


# ==========================================
# 13. APPEND AN ADDITIONAL SECURITY EVENT
# ==========================================

# Append mode preserves the existing report.
with report_file.open("a") as file:
    file.write(
        "Additional event: Multiple failed login attempts.\n"
    )

# Read the updated report.
report_contents = report_file.read_text()

print("\n--- Updated Security Report ---")
print(report_contents)


# ==========================================
# 14. FIND ALL LOG FILES USING GLOB()
# ==========================================

# glob("*.log") finds entries ending in .log.
# The for loop processes each matching entry.

print("\n--- Log Files ---")

log_files = log_folder.glob("*.log")

for file in log_files:
    print(file.name)


# ==========================================
# 15. LIST EVERYTHING INSIDE LOGS
# ==========================================

# iterdir() lists all immediate contents without filtering.

print("\n--- All Items Inside Logs ---")

for item in log_folder.iterdir():
    print(item.name)


# ==========================================
# 16. LIST EVERYTHING INSIDE REPORTS
# ==========================================

print("\n--- Reports Directory Contents ---")

for item in reports_folder.iterdir():
    print(item.name)


# ==========================================
# 17. DISPLAY ONLY FILES INSIDE BACKUPS
# ==========================================

# is_file() checks whether each entry is a file.
# The if statement filters out directories.

print("\n--- Backup Files ---")

for item in backups_folder.iterdir():

    if item.is_file():
        print(item.name)


# ==========================================
# 18. DISPLAY THE CURRENT WORKING DIRECTORY
# ==========================================

# cwd() returns the directory from which Python is running.
# This may differ from the directory containing this script.

current_folder = Path.cwd()

print("\n--- Path Information ---")

print("Current working directory:", current_folder)
print("Script directory:", Path(__file__).resolve().parent)


# ==========================================
# 19. COMPLETION MESSAGE
# ==========================================

print("\nPathlib practice completed successfully.")
