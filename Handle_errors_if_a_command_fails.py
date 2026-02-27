# Import subprocess module to run system commands
import subprocess

# Try block to handle exceptions that might occur during command execution
try:

    # Run the nmap command with service version detection on localhost
    # capture_output=True: Captures both stdout and stderr of the command
    # text=True: Makes the output a string (instead of bytes)
    # check=True: Raises a CalledProcessError if the command returns a non-zero exit code
    result = subprocess.run(["nmap","-sV", "localhost"], capture_output = True, text = True, check = True)

    # Store the standard output (stdout) of the command in a variable
    f_result = result.stdout

    # Print the output of the command to the console
    print("Here is your output of the commands:\n", f_result)

# Exception handling if the command fails
except subprocess.CalledProcessError as e:

    # This block is executed if the command returns a non-zero exit code
    print("Command failed!")

    # Print the error output (stderr) to understand why the command failed
    print("Error output:\n",e.stderr)

# Exception handling if the command is not found (e.g., nmap is not installed)
except FileNotFoundError:

    # This block handles the case when 'nmap' is not installed or the command is not found
    print("Nmap is not installed or not found in Path")
    
