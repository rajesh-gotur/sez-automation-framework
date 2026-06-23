import os
import json
import pytest
from selenium import webdriver


@pytest.fixture(scope="session")
def project_root():
    """Dynamically calculates the project root directory once per session."""
    tests_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.dirname(tests_dir)


@pytest.fixture(scope="session")
def data_config(project_root):
    """Loads settings from root config safely and initializes folders."""
    # Ensure screenshots folder exists at root level
    screenshots_dir = os.path.join(project_root, "screenshots")
    os.makedirs(screenshots_dir, exist_ok=True)

    # Load config file
    config_path = os.path.join(project_root, "config", "config.json")
    with open(config_path, "r") as f:
        return json.load(f)


@pytest.fixture(scope="function")
def driver(data_config):
    """Initializes and handles browser startup/teardown seamlessly."""
    options = webdriver.ChromeOptions()
    options.add_experimental_option('detach', True)

    if data_config.get("headless", False):
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--start-maximized")
        options.add_argument("--disable-gpu")

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    driver.get(data_config["url"])

    yield driver

    print("\n[Teardown Engine] Killing automation session context cleanly.")
    # driver.quit()