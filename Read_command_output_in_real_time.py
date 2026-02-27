# Import subprocess module to run system commands
import subprocess


# Start the ping command and capture its output
result = subprocess.Popen(["ping", "8.8.8.8"],          # Command to execute
                          text = True,                  # Convert output to text (string)
                          stdout = subprocess.PIPE      # Capture the command output
                          )

# Read and print the output line by line in real time
for line in result.stdout:

    # Print each line without extra spaces
    print(line.strip())


# Wait until the command finishes execution
result.wait()


# Print message after command is completed
print("Command finished")
