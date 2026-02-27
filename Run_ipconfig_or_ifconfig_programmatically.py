# Import subprocess module to run system commands
import subprocess


# Ask the user which operating system they are using
choose = input("Do you want to run in (windows or linux/macos: ").lower()


# Check if the user selected Windows
if choose == "windows":

    # Run the ipconfig command on Windows
    result = subprocess.run(["ipconfig"], capture_output=True, text = True)

    # Store the output of the command
    final_result = result.stdout

    # Print the command output
    print("Here is the output of the command: ",final_result)

else:
    # Run the ifconfig command on Linux or macOS
    result = subprocess.run(["ifconfig"], capture_output = True, text = True)


    # Store the output of the command
    final_result = result.stdout

    # Print the command output
    print("Here is the output of the command: ",final_result)
    
