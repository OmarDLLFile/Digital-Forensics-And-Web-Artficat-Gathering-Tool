
# core/cache_analyzer.py

import os
import pandas as pd

from datetime import datetime


CACHE_PATHS = [

    os.path.expanduser(
        "~/.cache/google-chrome/Default/Cache"
    ),

    os.path.expanduser(
        "~/.config/google-chrome/Default/Cache"
    )
]


SUSPICIOUS_EXTENSIONS = [

    ".exe",
    ".dll",
    ".bat",
    ".ps1",
    ".zip",
    ".rar",
    ".js"
]


def find_cache_path():

    for path in CACHE_PATHS:

        if os.path.exists(path):

            return path

    return None


def detect_suspicious_file(filename):

    filename = filename.lower()

    for extension in SUSPICIOUS_EXTENSIONS:

        if filename.endswith(extension):

            return True

    return False


def analyze_cache():

    cache_path = find_cache_path()

    if cache_path is None:

        return None

    cache_data = []

    for root, dirs, files in os.walk(
        cache_path
    ):

        for file in files:

            try:

                file_path = os.path.join(
                    root,
                    file
                )

                size = os.path.getsize(
                    file_path
                )

                modified_time = os.path.getmtime(
                    file_path
                )

                modified_time = datetime.fromtimestamp(
                    modified_time
                ).strftime(
                    "%Y-%m-%d %H:%M:%S"
                )

                extension = os.path.splitext(
                    file
                )[1]

                suspicious = detect_suspicious_file(
                    file
                )

                cache_data.append({

                    "file_name": file,
                    "extension": extension,
                    "size_bytes": size,
                    "modified_time": modified_time,
                    "suspicious": suspicious,
                    "path": file_path
                })

            except Exception as error:

                print(
                    f"[ERROR] {error}"
                )

    dataframe = pd.DataFrame(
        cache_data
    )

    return dataframe