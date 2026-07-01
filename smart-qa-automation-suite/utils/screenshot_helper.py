"""
screenshot_helper.py
---------------------
Handles saving screenshots into the /screenshots folder with a
timestamped, test-specific file name. Used automatically by conftest.py
whenever a test fails.
"""

import os
from datetime import datetime

SCREENSHOT_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "screenshots"
)


def take_screenshot(page, test_name: str) -> str:
    """
    Captures a full-page screenshot and saves it under /screenshots.
    Returns the file path so it can be attached to the HTML report.
    """
    os.makedirs(SCREENSHOT_DIR, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = test_name.replace("::", "_").replace("/", "_")
    file_path = os.path.join(SCREENSHOT_DIR, f"{safe_name}_{timestamp}.png")

    page.screenshot(path=file_path, full_page=True)
    return file_path
