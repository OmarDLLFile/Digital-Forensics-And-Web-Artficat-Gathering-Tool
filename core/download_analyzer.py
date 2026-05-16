# core/download_analyzer.py

import os
import shutil
import sqlite3
import pandas as pd

from datetime import datetime, timedelta


CHROME_HISTORY_PATH = os.path.expanduser(
    "~/.config/google-chrome/Default/History"
)

LOCAL_DB_PATH = (
    "data/browser_dbs/chrome_downloads.db"
)


SUSPICIOUS_EXTENSIONS = [

    ".exe",
    ".bat",
    ".cmd",
    ".scr",
    ".ps1",
    ".zip",
    ".rar",
    ".iso"
]


def convert_chrome_time(chrome_time):

    try:

        epoch_start = datetime(1601, 1, 1)

        converted = epoch_start + timedelta(
            microseconds=chrome_time
        )

        return converted.strftime(
            "%Y-%m-%d %H:%M:%S"
        )

    except Exception:

        return "Invalid"


def copy_download_database():

    if not os.path.exists(
        CHROME_HISTORY_PATH
    ):

        return False

    try:

        shutil.copy2(
            CHROME_HISTORY_PATH,
            LOCAL_DB_PATH
        )

        return True

    except Exception as error:

        print(
            f"[ERROR] Copy failed: {error}"
        )

        return False


def is_suspicious_file(path):

    if not isinstance(path, str):

        return False

    path = path.lower()

    for extension in SUSPICIOUS_EXTENSIONS:

        if path.endswith(extension):

            return True

    return False


def get_downloads():

    success = copy_download_database()

    if not success:

        return None

    try:

        connection = sqlite3.connect(
            LOCAL_DB_PATH
        )

        query = """
        SELECT
            downloads.id,
            downloads.target_path,
            downloads.total_bytes,
            downloads.received_bytes,
            downloads.start_time,
            downloads.end_time,
            downloads.state,
            downloads.danger_type,
            downloads.mime_type,
            downloads_url_chains.url
        FROM downloads
        LEFT JOIN downloads_url_chains
            ON downloads.id =
               downloads_url_chains.id
        ORDER BY downloads.start_time DESC
        LIMIT 100
        """

        dataframe = pd.read_sql_query(
            query,
            connection
        )

        connection.close()

    except Exception as error:

        print(
            f"[ERROR] get_downloads: {error}"
        )

        return None

    if dataframe.empty:

        return None

    dataframe["start_time"] = dataframe[
        "start_time"
    ].apply(convert_chrome_time)

    dataframe["end_time"] = dataframe[
        "end_time"
    ].apply(convert_chrome_time)

    dataframe["suspicious"] = dataframe[
        "target_path"
    ].apply(is_suspicious_file)

    return dataframe