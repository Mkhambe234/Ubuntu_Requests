#!/usr/bin/env python3
import os
import requests
from urllib.parse import urlparse
import time

def get_filename_from_url(url):
    parsed = urlparse(url)
    filename = os.path.basename(parsed.path)
    
    if not filename or '.' not in filename:
        timestamp = str(int(time.time()))
        filename = f"image_{timestamp}.jpg"
    
    return filename

def download_image(url, directory="Fetched_Images"):
    try:
        # Create directory if it doesn't exist
        os.makedirs(directory, exist_ok=True)
        print(f"✓ Directory '{directory}' ready")
        
        # Get the image
        print(f"Connecting to: {url}")
        response = requests.get(url, timeout=10)
        
        # Check for HTTP errors
        response.raise_for_status()
        
        # Get filename
        filename = get_filename_from_url(url)
        filepath = os.path.join(directory, filename)
        
        # Save the image
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        print(f"✓ Image saved successfully as: {filepath}")
        print(f"✓ File size: {len(response.content)} bytes")
        
    except requests.exceptions.Timeout:
        print("✗ Error: Connection timed out. Please try again.")
    except requests.exceptions.ConnectionError:
        print("✗ Error: Could not connect to the server. Check your internet connection.")
    except requests.exceptions.HTTPError as e:
        print(f"✗ HTTP Error: {e}")
        print("  The server returned an error. Please check if the URL is correct.")
    except requests.exceptions.RequestException as e:
        print(f"✗ Request Error: {e}")
    except OSError as e:
        print(f"✗ File System Error: {e}")
        print("  Could not save the file. Check permissions and disk space.")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")

def main():
    print("=" * 50)
    print("Simple Image Downloader")
    print("   Connecting communities through shared images")
    print("=" * 50)
    
    while True:
        # Get URL from user
        url = input("\nEnter image URL (or 'quit' to exit): ").strip()
        
        if url.lower() in ['quit', 'exit', 'q']:
            print("Thanks for using Image Downloader! ")
            break
        
        if not url:
            print("Please enter a valid URL.")
            continue
        
        if not url.startswith(('http://', 'https://')):
            print("Please enter a URL starting with http:// or https://")
            continue
        
        # Download the image
        download_image(url)
        
        # Ask if user wants to continue
        continue_choice = input("\nDownload another image? (y/n): ").strip().lower()
        if continue_choice in ['n', 'no']:
            print("Thanks for using Image Downloader!")
            break

if __name__ == "__main__":
    main()