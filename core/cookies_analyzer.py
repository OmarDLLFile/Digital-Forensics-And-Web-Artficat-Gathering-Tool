# core/cookies_analyzer.py

import os
import shutil
import sqlite3
import pandas as pd


COOKIE_DB_PATH = os.path.expanduser(
    "~/.config/google-chrome/Default/Cookies"
)

LOCAL_COOKIE_DB = (
    "data/browser_dbs/chrome_cookies.db"
)


def copy_cookie_database():

    if not os.path.exists(
        COOKIE_DB_PATH
    ):

        return False

    shutil.copy2(
        COOKIE_DB_PATH,
        LOCAL_COOKIE_DB
    )

    return True


def analyze_cookies():

    success = copy_cookie_database()

    if not success:

        return None

    connection = sqlite3.connect(
        LOCAL_COOKIE_DB
    )

    query = """
    SELECT
        host_key,
        name,
        expires_utc,
        is_secure,
        is_httponly
    FROM cookies
    LIMIT 100
    """

    try:

        dataframe = pd.read_sql_query(
            query,
            connection
        )

    except Exception:

        connection.close()

        return None

    connection.close()

    dataframe.rename(
        columns={

            "host_key": "domain",
            "name": "cookie_name",
            "expires_utc": "expiration",
            "is_secure": "secure",
            "is_httponly": "httponly"
        },

        inplace=True
    )

    return dataframe