"""Configuration loader and default settings manager for pipeline_value_finder"""

import configparser
import sys
from pathlib import Path

BASE_DIR = Path(getattr(sys, "_MEIPASS", Path(__file__).parent.parent.parent))
CONFIG_PATH = BASE_DIR / "settings.ini"


def load_settings():
    """
    Load settings from settings.ini, creating defaults if missing
    :returns:
        dict: Configuration values for gitlab access and search
    """
    if not CONFIG_PATH.exists():
        _create_default_config()
    config = configparser.ConfigParser()

    config.read(CONFIG_PATH)

    return {
        "gitlab_url": config.get("gitlab", "url"),
        "gitlab_token": config.get("gitlab", "token"),
        "project_id": config.get("gitlab", "project_id"),
        "time_offset_days": config.get("search", "time_offset_days"),
        "time_offset_hours": config.get("search", "time_offset_hours"),
        "search_text": config.get("search", "search_text"),
        "job_name": config.get("search", "job_name"),
    }


def _create_default_config():
    """Create default settings.ini file"""
    config = configparser.ConfigParser()

    config["gitlab"] = {
        "url": "",
        "token": "",
        "project_id": "",
    }

    config["search"] = {
        "time_offset_days": "",
        "time_offset_hours": "",
        "search_text": "",
        "job_name": "",
    }

    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        config.write(f)
