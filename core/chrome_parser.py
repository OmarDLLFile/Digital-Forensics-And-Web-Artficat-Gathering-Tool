# core/chrome_parser.py

import os
import shutil
import sqlite3
import pandas as pd

from datetime import datetime, timedelta

from core.threat_detector import (
    detect_suspicious
)


CHROME_HISTORY_PATH = os.path.expanduser(
    "~/.config/google-chrome/Default/History"
)

LOCAL_DB_PATH = (
    "data/browser_dbs/chrome_history.db"
)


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


def copy_history_database():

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
            f"[ERROR] Failed to copy DB: {error}"
        )

        return False


def get_history():

    success = copy_history_database()

    if not success:

        return None

    try:

        connection = sqlite3.connect(
            LOCAL_DB_PATH
        )

        query = """
        SELECT
            urls.url,
            urls.title,
            visits.visit_time
        FROM urls
        JOIN visits
        ON urls.id = visits.url
        ORDER BY visits.visit_time DESC
        LIMIT 100
        """

        dataframe = pd.read_sql_query(
            query,
            connection
        )

        connection.close()

    except Exception as error:

        print(
            f"[ERROR] Database read failed: {error}"
        )

        return None

    if dataframe.empty:

        return None

    dataframe["visit_time"] = dataframe[
        "visit_time"
    ].apply(convert_chrome_time)

    dataframe["threats"] = dataframe[
        "url"
    ].apply(
        lambda url: detect_suspicious(
            str(url)
        )
    )

    dataframe["suspicious"] = dataframe[
        "threats"
    ].apply(
        lambda threats: len(threats) > 0
    )

    return dataframe