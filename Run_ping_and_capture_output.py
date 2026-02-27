# Import the subprocess module to run system commands from Python
import subprocess

# Run the ping command with 4 packets to the IP address 8.8.8.8
# capture_output=True captures the command's output (stdout and stderr)
# text=True converts the output from bytes to a string
#use "-c for linux/macos and,  -n for windows"
result = subprocess.run(["ping","-c", "4" , "8.8.8.8"], capture_output = True, text = True)


# Store the standard output (stdout) of the ping command in a variable
final_result = result.stdout


# Print the output of the ping command
print("Here is output of the command:\n",final_result)
