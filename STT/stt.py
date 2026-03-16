import subprocess
import sys

# Install necessary packages if not already installed
required_packages = ['SpeechRecognition', 'PyAudio']

for package in required_packages:
    try:
        __import__(package)
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])

import speech_recognition as sr

# Initialize recognizer
r = sr.Recognizer()

# Set advanced configurations for optimal performance
r.dynamic_energy_adjustment_damping = 0.5
r.dynamic_energy_ratio = 0.9
r.dynamic_energy_threshold = False
r.pause_threshold = 0.5
r.operation_timeout = None
r.non_speaking_duration = 0.3

# Function to capture and recognize speech from the microphone
def listen():
    with sr.Microphone() as source:
        print("Adjusting for background noise... Please wait.")
        r.adjust_for_ambient_noise(source)
        print("Listening...")
        
        # Capture the audio from the microphone
        audio = r.listen(source)
        
        try:
            print("Recognizing speech...")
            text = r.recognize_google(audio)
            print("Recognized text:", text)
            return text
        except sr.UnknownValueError:
            print("Sorry, I could not understand the audio.")
        except sr.RequestError:
            print("Could not request results from Google Speech Recognition service.")

# Call the function to start real-time speech recognition
if __name__ == "__main__":
    listen()
