
import os
import shutil

source = input("Enter source folder path: ")

destination = os.path.join(source, "JPG_Images")

os.makedirs(destination, exist_ok=True)
if os.path.isdir(source):

    count = 0

    for filename in os.listdir(source):

        if filename.lower().endswith(".jpg"):

            old_path = os.path.join(source, filename)
            new_path = os.path.join(destination, filename)

            if os.path.isfile(old_path):
                if not os.path.exists(new_path):

                    shutil.move(old_path, new_path)

                    print("Moved:", filename)
                    count += 1

    print("\nAutomation completed!")
    print("Total JPG files moved:", count)

else:
    print("Invalid folder path!")
