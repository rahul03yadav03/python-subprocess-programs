# Import subprocess module to run system commands
import subprocess

# Open (or create) a file named 'redirect.txt' in write mode
with open("redirect.txt", "w") as f:

    # Run the ping command:
    # - "-c 4" means send 4 ping packets (Linux/macOS)
    # - "8.8.8.8" is the target IP address (Google DNS)
    # - stdout=f redirects the command output into redirect.txt
    # - text=True converts output from bytes to string
    #use "-c for linux/macos, and for windows use -n "
    result = subprocess.run(["ping","-c", "4", "8.8.8.8"],
                            stdout = f,
                            text = True

                           )



# Print confirmation message after command execution    
print("Ping output redirected to redirect.txt")
