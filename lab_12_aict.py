#improved in a meaningful way
#lab10
# --- INPUT SECTION ---
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
number_of_backup_copies = int(input("Enter number of backup copies: "))

# --- PROCESSING SECTION ---
total_mb = file_count * average_size_mb
total_gb = total_mb / 1024

total_copies = 1 + number_of_backup_copies
total_storage_with_backups_mb = total_mb * total_copies
total_storage_with_backups_gb = total_gb * total_copies

total_megabits = total_mb * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

# --- OUTPUT SECTION ---
print("\n--- Storage & Transfer Summary ---")
print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Total storage with backups (MB):", total_storage_with_backups_mb)
print("Approx. total storage with backups (GB):", total_storage_with_backups_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)

#lab12
storage_used = float(input("Storage used (GB): "))
capacity = float(input("Drive capacity (GB): "))
usage_percent = (storage_used / capacity) * 100
 
if usage_percent < 70:
    print("Storage status: OK")
elif usage_percent <= 90:
    print("Storage status: Warning")
else:
    print("Storage status: Critical")

number_of_files = int(input("How many files? "))
total_mb = 0
 
for file_number in range(1, number_of_files + 1):
    file_mb = float(input("Enter size for file " + str(file_number) + " (MB): "))
    total_mb = total_mb + file_mb
 
print("Total size (MB):", total_mb)
print("Total size (GB):", round(total_mb / 1024, 2))  # Added GB conversion output


number_of_files = int(input("How many files? "))
while number_of_files <= 0:
    print("Enter a number greater than zero.")
    number_of_files = int(input("How many files? "))

#Task 4
    number_of_files = int(input("Number of files: "))
while number_of_files <= 0:
    print("Number of files must be greater than zero.")
    number_of_files = int(input("Number of files: "))
 
available_gb = float(input("Available storage (GB): "))
while available_gb <= 0:
    print("Available storage must be positive.")
    available_gb = float(input("Available storage (GB): "))
 
speed_mbps = float(input("Transfer speed (Mbps): "))
while speed_mbps <= 0:
    print("Transfer speed must be positive.")
    speed_mbps = float(input("Transfer speed (Mbps): "))
 
total_mb = 0
for file_number in range(1, number_of_files + 1):
    file_mb = float(input("Size of file " + str(file_number) + " (MB): "))
    while file_mb <= 0:
        print("File size must be positive.")
        file_mb = float(input("Re-enter file size (MB): "))
    total_mb = total_mb + file_mb
 
total_gb = total_mb / 1024
print("Total size converted to GB:", round(total_gb, 2))  # Added GB conversion output

transfer_seconds = (total_mb * 8) / speed_mbps
 
if total_gb <= available_gb:
    print("Storage result: FITS")
    print("Remaining GB:", round(available_gb - total_gb, 2))
else:
    print("Storage result: DOES NOT FIT")
    print("Shortfall GB:", round(total_gb - available_gb, 2))
 
if transfer_seconds < 60:
    print("Transfer category: short")
elif transfer_seconds <= 600:
    print("Transfer category: moderate")
else:
    print("Transfer category: long")


  #---TEST CASES---
    #test case A
    #fixed
if total_gb == available_gb:
    print("Equal")
else:
    print("Not Equal")
    #test case B
   #fixed
total = 0

for i in range(3):
    value = float(input("Value: "))
    total = total + value

print("Total:", total)
    #test case C
    #fixed
number = int(input("Positive number: "))

while number <= 0:
    print("Try again")
    number = int(input("Positive number: "))

print("Valid number:", number)


# Completed control flow and validation
