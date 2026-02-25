# Project: Member Subscription Manager
# Description: Automatically sorts active and inactive members into separate files.

import os

def setup_files(current_mem, ex_mem):
    """Creates initial sample data for the demonstration."""
    header = "Membership No  Date Joined  Active  \n"
    data = [
        "10001          2020-01-12   yes     \n",
        "10002          2020-02-15   no      \n",
        "10003          2021-03-10   yes     \n",
        "10004          2021-05-22   no      \n",
        "10005          2022-01-05   yes     \n"
    ]
    
    with open(current_mem, 'w') as f:
        f.write(header)
        f.writelines(data)
    
    # Create empty inactive file
    with open(ex_mem, 'w') as f:
        f.write(header)

def clean_files(current_mem, ex_mem):
    """
    Removes inactive members ('no') from current_mem and 
    appends them to ex_mem.
    """
    # Open current_mem in r+ (read/write) and ex_mem in a+ (append/read)
    with open(current_mem, 'r+') as write_file:
        with open(ex_mem, 'a+') as append_file:
            
            # Step 1: Read all data
            write_file.seek(0)
            members = write_file.readlines()
            
            # Step 2: Separate the header
            header = members[0]
            members.pop(0)
            
            # Step 3: Filter inactive members
            inactive = [member for member in members if ('no' in member)]
            
            # Step 4: Reset cursor and write header back
            write_file.seek(0)
            write_file.write(header)
            
            # Step 5: Sort members into respective files
            for member in members:
                if member in inactive:
                    append_file.write(member)
                else:
                    write_file.write(member)
            
            # Step 6: Remove leftover data from the original file
            write_file.truncate()

def view_files(current_mem, ex_mem):
    """Helper function to print file contents to the console."""
    print("\n--- Current Active Members ---")
    with open(current_mem, 'r') as f:
        print(f.read())
        
    print("--- Inactive Members (Archive) ---")
    with open(ex_mem, 'r') as f:
        print(f.read())

# --- Execution ---
if __name__ == "__main__":
    mem_reg = 'members.txt'
    ex_reg = 'inactive.txt'
    
    print("Initializing project files...")
    setup_files(mem_reg, ex_reg)
    
    print("Cleaning files (Moving 'no' members to archive)...")
    clean_files(mem_reg, ex_reg)
    
    view_files(mem_reg, ex_reg)
    print("Process Complete.")