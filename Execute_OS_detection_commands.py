# Import subprocess module to run system commands
import subprocess

#Ask the user for the target IP address
target = input("Enter your target IP: ")

# Nmap OS detection command (works on Windows, Linux, and macOS if Nmap is installed)
command = ["nmap", "-O", target]

# Run the command and capture output
result = subprocess.run(command, capture_output=True, text = True)

# Check if the command ran successfully
if result.returncode == 0:
    print("here is your command output:\n", result.stdout)

else:

    # Print error if something went wrong
    print("Error:\n",result.stderr)
