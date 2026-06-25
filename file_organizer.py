import os
import shutil


# Location of Downloads folder
downloads_folder = os.path.expanduser("~/Downloads")


# File categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav", ".flac"],
    "Programs": [".exe", ".msi"],
    "Compressed": [".zip", ".rar", ".7z"]
}


def organize_files():

    # Get all files in Downloads
    files = os.listdir(downloads_folder)


    for file in files:

        file_path = os.path.join(downloads_folder, file)


        # Skip folders
        if os.path.isdir(file_path):
            continue


        # Get file extension
        extension = os.path.splitext(file)[1].lower()


        moved = False


        # Check category
        for folder, extensions in file_types.items():

            if extension in extensions:

                folder_path = os.path.join(downloads_folder, folder)


                # Create folder if it does not exist
                if not os.path.exists(folder_path):
                    os.mkdir(folder_path)


                # Move file
                shutil.move(file_path, folder_path)

                print(f"Moved {file} → {folder}")

                moved = True
                break


        # Unknown files
        if not moved:

            other_folder = os.path.join(downloads_folder, "Others")

            if not os.path.exists(other_folder):
                os.mkdir(other_folder)


            shutil.move(file_path, other_folder)

            print(f"Moved {file} → Others")



# Run program
organize_files()

print("Downloads folder organized successfully!")