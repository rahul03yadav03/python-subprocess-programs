# Import subprocess module to run external commands
import subprocess


# This program works on Windows, macOS, and Linux (if Nmap is installed)
# Run the nmap command to scan localhost and detect service versions
# capture_output=True captures the output of the command
# text=True converts the output into a readable string
result = subprocess.run(["nmap", "-sV", "localhost"], capture_output = True, text = True)

# Store the output of the nmap command
f_result = result.stdout


# Print the output of the command
print("Here is a command output:\n",f_result)
