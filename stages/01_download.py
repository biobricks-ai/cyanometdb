import os
import requests

def download_file(url, filepath):
    response = requests.get(url, stream=True)
    if response.status_code == 200:
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
    else:
        raise Exception(f"Failed to download {url}, status: {response.status_code}")

if __name__ == "__main__":
    os.makedirs("download", exist_ok=True)
    url = "https://zenodo.org/api/records/13854577/files/CyanoMetDB_V03_2024.csv/content"
    print(f"Downloading {url}...")
    download_file(url, "download/CyanoMetDB_V03_2024.csv")
    print("Download complete.")
