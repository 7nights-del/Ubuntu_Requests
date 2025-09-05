"""
Ubuntu-Inspired Image Fetcher
"I am because we are"

This script fetches an image from a user-provided URL
and saves it into a 'Fetched_Images' directory.
"""

import os
import requests
from urllib.parse import urlparse

# Prompt the user for an image URL
url = input("Enter the image URL: ")

try:
    # Fetch the image
    response = requests.get(url, stream=True)
    response.raise_for_status()  # Check for HTTP errors

    # Create directory if it doesn't exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    # Extract filename from URL
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    # Get content type and determine extension
    content_type = response.headers.get('content-type', '').lower()
    if 'jpeg' in content_type or 'jpg' in content_type:
        ext = '.jpg'
    elif 'png' in content_type:
        ext = '.png'
    elif 'gif' in content_type:
        ext = '.gif'
    elif 'webp' in content_type:
        ext = '.webp'
    else:
        ext = '.jpg'  # default

    if not filename:  # If no filename found, generate one
        filename = f"downloaded_image{ext}"
    elif not any(filename.lower().endswith(e) for e in ['.jpg', '.jpeg', '.png', '.gif', '.webp']):
        filename += ext

    # Save path
    file_path = os.path.join(save_dir, filename)

    # Save the image in binary mode
    with open(file_path, "wb") as f:
        for chunk in response.iter_content(1024):
            f.write(chunk)

    print(f"✅ Image saved successfully as {file_path}")

except requests.exceptions.RequestException as e:
    print(f"❌ Failed to fetch the image: {e}")
