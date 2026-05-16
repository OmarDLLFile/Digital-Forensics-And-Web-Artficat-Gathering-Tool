# core/extension_analyzer.py

import os
import json
import pandas as pd


EXTENSIONS_PATH = os.path.expanduser(
    "~/.config/google-chrome/Default/Extensions"
)


SUSPICIOUS_PERMISSIONS = [

    "tabs",
    "cookies",
    "history",
    "downloads",
    "webRequest",
    "webRequestBlocking",
    "nativeMessaging",
    "<all_urls>"
]


def is_suspicious(permissions):

    for permission in permissions:

        if permission in SUSPICIOUS_PERMISSIONS:

            return True

    return False


def extract_extensions():

    if not os.path.exists(
        EXTENSIONS_PATH
    ):

        return None

    extensions_data = []

    for extension_id in os.listdir(
        EXTENSIONS_PATH
    ):

        extension_path = os.path.join(
            EXTENSIONS_PATH,
            extension_id
        )

        if not os.path.isdir(
            extension_path
        ):

            continue

        versions = os.listdir(
            extension_path
        )

        for version in versions:

            manifest_path = os.path.join(
                extension_path,
                version,
                "manifest.json"
            )

            if not os.path.exists(
                manifest_path
            ):

                continue

            try:

                with open(
                    manifest_path,
                    "r",
                    encoding="utf-8"
                ) as file:

                    manifest = json.load(file)

                name = manifest.get(
                    "name",
                    "Unknown"
                )

                version_value = manifest.get(
                    "version",
                    "Unknown"
                )

                description = manifest.get(
                    "description",
                    "No Description"
                )

                permissions = manifest.get(
                    "permissions",
                    []
                )

                suspicious = is_suspicious(
                    permissions
                )

                extensions_data.append({

                    "name": name,
                    "version": version_value,
                    "description": description,
                    "permissions": ", ".join(
                        permissions
                    ),
                    "suspicious": suspicious
                })

            except Exception as error:

                print(
                    f"Error reading manifest: {error}"
                )

    dataframe = pd.DataFrame(
        extensions_data
    )

    return dataframe