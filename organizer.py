import os
import shutil

# Define where to look and how to sort extensions
TARGET_DIR = "./test_dir"

TRACKED_EXTENSIONS = {
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg"],
    "Archives": [".zip", ".tar", ".gz", ".rar"],
    "Scripts": [".sh", ".py", ".js"]
}

def clean_folder(target_directory):
    print(f"🧹 Scanning '{target_directory}' to organize files...")
    
    if not os.path.exists(target_directory):
        print("❌ Target directory does not exist.")
        return

    # Loop through every item inside the target directory
    for filename in os.listdir(target_directory):
        file_path = os.path.join(target_directory, filename)
        
        # Skip if it's a directory
        if os.path.isdir(file_path):
            continue
            
        # Get file extension in lowercase
        _, ext = os.path.splitext(filename)
        ext = ext.lower()
        
        # Match extension to its destination folder
        moved = False
        for folder_name, extensions in TRACKED_EXTENSIONS.items():
            if ext in extensions:
                dest_folder = os.path.join(target_directory, folder_name)
                
                # Make the destination folder if it doesn't exist yet
                os.makedirs(dest_folder, exist_ok=True)
                
                # Move the file safely
                shutil.move(file_path, os.path.join(dest_folder, filename))
                print(f"📁 Moved {filename} -> {folder_name}/")
                moved = True
                break
                
        if not moved:
            print(f"ℹ️ Skipped {filename} (Unknown file type)")

if __name__ == "__main__":
    clean_folder(TARGET_DIR)