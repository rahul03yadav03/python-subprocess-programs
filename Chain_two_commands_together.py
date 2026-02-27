# Import subprocess module to run system commands
import subprocess
import platform

# Check the operating system
if platform.system() == "Windows":
    # On Windows, use 'dir /B' to list files and 'findstr' to filter
    # '/C' executes the command and then terminates cmd.exe
    p1 = subprocess.Popen(["cmd", "/C", "dir", "/B"],  # '/B' gives a bare listing without additional details
                          stdout=subprocess.PIPE,  # Capture the output of the 'dir' command
                          text=True
                          )

    p2 = subprocess.Popen(["findstr", "py"],  # Use 'findstr' to filter files containing 'py'
                          stdin=p1.stdout,
                          stdout=subprocess.PIPE,
                          text=True
                          )
else:
    # On Linux/macOS, use 'ls' to list files and 'grep' to filter
    p1 = subprocess.Popen(["ls"],
                          stdout=subprocess.PIPE,
                          text=True
                          )

    p2 = subprocess.Popen(["grep", "py"],  # Use 'grep' to filter files containing 'py'
                          stdin=p1.stdout,
                          stdout=subprocess.PIPE,
                          text=True
                          )

# Wait for the second process (findstr or grep) to finish and capture the output
output = p2.communicate()[0]  # Capture the output of the second process

# Print the output (files containing "py")
print(output)
