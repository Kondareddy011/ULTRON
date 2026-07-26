# skills/file_search.py

import os


def find_file(
    root_path,
    file_name
):

    for root, dirs, files in os.walk(root_path):

        for file in files:

            if file_name.lower() in file.lower():

                return os.path.join(
                    root,
                    file
                )

    return None