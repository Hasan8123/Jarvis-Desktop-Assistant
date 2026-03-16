import subprocess
import sys
import webbrowser
import threading
from googlesearch import search
from TTS.tts import speak

# Function to check if a package is installed and install it if not
def install_package(package_name):
    try:
        __import__(package_name)
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])

# Install googlesearch-python if not installed
install_package("googlesearch-python")

# Function to perform Google search and return the top results
def google_search(query, num_results=5):
    results = []
    for url in search(query, num_results=num_results):
        results.append(url)
    return results

# Function to open URLs in a web browser
def open_urls(urls):
    for url in urls:
        webbrowser.open(url)

# Function to handle searching and opening URLs concurrently
def search_and_open(term, num_results):
    print(f"Searching for: {term}")
    top_urls = google_search(term, num_results)
    print(f"Top {num_results} results for '{term}':")
    for idx, url in enumerate(top_urls, 1):
        print(f"{idx}. {url}")
    
    # Open the top URLs in a web browser
    open_urls(top_urls)
    print("Opening URLs...\n")

# Main automation function
def open_WEB(search_terms, num_results=1):
    search_terms = search_terms.split(" ")
    
    # Create a thread for each search term
    speak('opening..')
    threads = []
    for term in search_terms:
        thread = threading.Thread(target=search_and_open, args=(term, num_results))
        threads.append(thread)
        thread.start()
    
    # Wait for all threads to finish
    for thread in threads:
        thread.join()

