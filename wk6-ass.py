

import requests
import os
import hashlib
from urllib.parse import urlparse

def fetch_image(url, download_dir="Fetched_Images"):
    try:
        # Create directory if it doesn't exist
        os.makedirs(download_dir, exist_ok=True)

        # Fetch the image
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()  # Raise exception for bad status codes

        # --- Check Content-Type header ---
        content_type = response.headers.get("Content-Type", "")
        ext = ""
        if "jpeg" in content_type:
            ext = ".jpg"
        elif "png" in content_type:
            ext = ".png"
        elif "gif" in content_type:
            ext = ".gif"
        elif "webp" in content_type:
            ext = ".webp"

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename or missing extension, use default with correct ext
        if not filename or "." not in filename:
            filename = "downloaded_image" + (ext if ext else ".jpg")

        # Ensure file has extension
        if not os.path.splitext(filename)[1] and ext:
            filename += ext

        filepath = os.path.join(download_dir, filename)

        # --- Prevent duplicates using hash ---
        file_hash = hashlib.md5(response.content).hexdigest()
        hashed_filename = f"{file_hash[:10]}_{filename}"
        filepath = os.path.join(download_dir, hashed_filename)

        if os.path.exists(filepath):
            print(f"⚠ Duplicate skipped: {filename}")
            return

        # Save the image
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls = input("Please enter one or more image URLs (comma-separated): ")
    urls = [u.strip() for u in urls.split(",") if u.strip()]

    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()

