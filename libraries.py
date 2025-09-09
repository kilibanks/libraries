import requests
import os
import hashlib
from urllib.parse import urlparse

def download_images(urls):
    os.makedirs("Fetched_Images", exist_ok=True)
    seen_hashes = set()  # store file hashes to prevent duplicates

    for url in urls:
        print(f"\nFetching: {url}")
        try:
            response = requests.get(url, timeout=10, stream=True)
            response.raise_for_status()

            content_type = response.headers.get("Content-Type", "")
            content_length = response.headers.get("Content-Length")

            if not content_type.startswith("image/"):
                print(f"✗ Skipping (not an image): {content_type}")
                continue

            if content_length and int(content_length) > 10_000_000:
                print(f"✗ Skipping (file too large: {int(content_length)/1_000_000:.2f} MB)")
                continue

            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            if not filename:
                filename = "downloaded_image.jpg"

            filepath = os.path.join("Fetched_Images", filename)

            temp_data = response.content
            file_hash = hashlib.md5(temp_data).hexdigest()

            if file_hash in seen_hashes:
                print("✗ Duplicate image skipped.")
                continue
            seen_hashes.add(file_hash)


            with open(filepath, "wb") as f:
                f.write(temp_data)

            print(f"✓ Saved: {filename} ({content_type}, {len(temp_data)} bytes)")

        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error: {e}")
        except Exception as e:
            print(f"✗ An error occurred: {e}")


def main():
    print("Welcome to the Multi-Image Fetcher 🖼️")
    print("Mindfully downloading safe, non-duplicate images...\n")

    urls_input = input("Enter image URLs (comma-separated): ")
    urls = [u.strip() for u in urls_input.split(",") if u.strip()]

    if urls:
        download_images(urls)
    else:
        print("✗ No URLs provided.")


if __name__ == "__main__":
    main()
