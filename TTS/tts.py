import subprocess
import pyttsx3
import random
import sys

# Function to install required packages
def install_requirements():
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'pyttsx3'])
    except subprocess.CalledProcessError as e:
        print(f"Error occurred while installing dependencies: {e}")
        exit()

# Function to initialize the pyttsx3 engine and set up the speech properties
def init_tts_engine(voice_id=None):
    engine = pyttsx3.init()
    
    # Set voice ID if provided
    voices = engine.getProperty('voices')
    if voice_id is not None:
        try:
            engine.setProperty('voice', voices[voice_id].id)
        except IndexError:
            print(f"Invalid voice ID {voice_id}, using default voice.")
    
    return engine

# Function to vary pitch randomly and speak the given text
def speak(text, voice_id=1):
    engine = init_tts_engine(voice_id)
    
    # Get the current pitch value and set a random variation
    pitch = random.randint(100, 200)  # Pitch range can be adjusted as needed
    engine.setProperty('pitch', pitch)
    
    # Speak the text
    engine.say(text)
    engine.runAndWait()

# Check if pyttsx3 is installed, else install it
try:
    import pyttsx3
except ImportError:
    print("pyttsx3 is not installed. Installing now...")
    install_requirements()

# Example usage of the speak function
if __name__ == "__main__":
    # Customize the text and voice ID as required
    text_to_speak = "Hello, how are you doing today?"
    voice_id = 1  # Use a different voice ID (0 for male, 1 for female, etc.)
    
    # Speak the text with random pitch variation
    speak(text_to_speak, voice_id)
