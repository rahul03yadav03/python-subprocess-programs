# Import subprocess module to run system commands
import subprocess


# Ask the user which operating system they are using
choose = input("Do you want to run in (windows or linux/macos: ").lower()

# Ask the user for the process ID (PID)
pid = input("Enter the process ID (PID) to kill: ")

# Check if the user selected Windows
if choose == "windows":

    # Kill process on Windows using taskkill command
    subprocess.run(["taskkill", "/PID",pid, "/F"], text=True)

else:

    # Kill process on Linux or macOS using kill command
    subprocess.run(["kill","-9", pid], text=True)

# Print confirmation message
print("Process kill command executed.")

    
