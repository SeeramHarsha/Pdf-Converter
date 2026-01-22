import os
import urllib.request
import zipfile
import shutil

def setup_poppler():
    url = "https://github.com/oschwartz10612/poppler-windows/releases/download/v24.08.0-0/Release-24.08.0-0.zip"
    zip_path = "poppler.zip"
    temp_dir = "poppler_temp"
    final_dir = "poppler"

    if os.path.exists(final_dir):
        print("Poppler folder already exists. Skipping.")
        return

    print("Downloading Poppler (approx 40MB)... This may take a minute.")
    try:
        urllib.request.urlretrieve(url, zip_path)
        print("Download complete. Extracting...")
        
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(temp_dir)
        
        # The zip contains a single folder like 'Release-24.08.0-0'
        inner_folder = os.listdir(temp_dir)[0]
        src_path = os.path.join(temp_dir, inner_folder)
        
        shutil.move(src_path, final_dir)
        print(f"Extraction complete. Poppler moved to '{final_dir}'.")
        
    except Exception as e:
        print(f"Error during setup: {e}")
    finally:
        # Cleanup
        if os.path.exists(zip_path):
            os.remove(zip_path)
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir)

if __name__ == "__main__":
    setup_poppler()
