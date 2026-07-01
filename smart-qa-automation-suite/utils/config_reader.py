"""
config_reader.py
-----------------
Centralized reader for config/config.json so that base URL, credentials,
and timeouts are never hard-coded inside test files or page objects.
"""

import json
import os

# Path to config.json relative to project root
CONFIG_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "config",
    "config.json",
)


class ConfigReader:
    _data = None

    @classmethod
    def _load(cls):
        if cls._data is None:
            with open(CONFIG_PATH, "r") as f:
                cls._data = json.load(f)
        return cls._data

    @classmethod
    def get(cls, key: str):
        """Get a top-level value from config.json, e.g. ConfigReader.get('base_url')"""
        return cls._load().get(key)

    @classmethod
    def get_user(cls, user_type: str = "valid_user"):
        """Get a nested user dict, e.g. ConfigReader.get_user('locked_user')"""
        return cls._load().get(user_type)
