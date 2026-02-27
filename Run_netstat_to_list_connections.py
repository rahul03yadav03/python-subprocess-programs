# Import subprocess module to run system commands
# Import platform module to detect the OS
import subprocess
import platform


# Check if the system is Windows
if platform.system() == "Windows":

    # Command for Windows to show connections with PID
    command = ["netstat", "-ano"]

else:

    # Command for Linux/macOS to show all connections
    command = ["netstat", "-an"]


# Run the netstat command and capture its output
result = subprocess.run(command, capture_output = True, text = True)


# Store the output of the command
final_result = result.stdout


# Print the output
print("Here is output of the command: \n",final_result)
