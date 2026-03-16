import subprocess
import sys
import platform
from TTS.tts import speak

def open_application(app_name):
    try:
        # Identify the platform and choose the appropriate method to open apps
        current_platform = platform.system().lower()

        if current_platform == "windows":
            # For Windows, we use the 'start' command
            subprocess.run(["start", app_name], shell=True, check=True)
        elif current_platform == "linux":
            # For Linux, we try to open the app by its name (if it's in PATH)
            subprocess.run([app_name], check=True)
        elif current_platform == "darwin":  # macOS
            # For macOS, use the 'open' command
            subprocess.run(["open", "-a", app_name], check=True)
        else:
            print(f"Unsupported platform: {current_platform}")
            sys.exit(1)
        
        print(f"Successfully opened {app_name}")

    except subprocess.CalledProcessError:
        print(f"Error: Could not open the application '{app_name}'")
    except FileNotFoundError:
        print(f"Error: Application '{app_name}' not found or not in PATH")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def OpenApp(apps_input):
    speak("opening..")
    # Accept user input for application names
    apps_input = apps_input.strip(" ")
    
    if not apps_input:
        print("No applications entered. Exiting...")
        sys.exit(0)

    # Split the input string into a list of app names
    apps = apps_input.split()
    
    # Open each application
    for app in apps:
        open_application(app)

