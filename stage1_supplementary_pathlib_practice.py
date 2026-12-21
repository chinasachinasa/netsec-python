
from pathlib import Path

# ==========================================
# 1. DEFINE THE MAIN PROJECT DIRECTORY
# ==========================================

project_folder = Path(__file__).resolve().parent

print("Project folder:", project_folder)
print("Path type:", type(project_folder))


# ==========================================
# 2. DEFINE THE SUBDIRECTORIES
# ==========================================

log_folder = project_folder / "logs"
reports_folder = project_folder / "reports"
backups_folder = project_folder / "backups"


# ==========================================
# 3. CREATE THE DIRECTORIES
# ==========================================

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

# Write the initial message only if the file does not exist
if not log_file.exists():
    log_file.write_text("Firewall monitoring started.\n")
    print("Firewall log file created.")
else:
    print("Firewall log file already exists.")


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
# 8. EXTRACT FILE INFORMATION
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

print("\nPathlib practice completed.")


#Creating and writing a security report

report_file = reports_folder / "security_report.txt"

# EXERCISE 6: Create and write a security report

report_file.write_text(
    "NETWORK SECURITY REPORT\n"
    "=======================\n"
    "Device: Router R1\n"
    "Status: Online\n"
    "Security event: Suspicious login detected\n"
)

print("Security report created.")


# Read the security report

report_contents = report_file.read_text()

print("\n--- Security Report ---")
print(report_contents)


# Append an additional security event
with report_file.open("a") as file:
    file.write("Additional event: Multiple failed login attempts.\n")

# Read the updated report
report_contents = report_file.read_text()

print("\n--- Updated Security Report ---")
print(report_contents)