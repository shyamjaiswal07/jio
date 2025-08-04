# Configuration file for Jio Automation

# Browser Settings
BROWSER_SETTINGS = {
    "headless": False,  # Set to True for headless mode
    "window_size": "1920,1080",
    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "timeout": 20,  # seconds
    "implicit_wait": 10  # seconds
}

# Target URL
TARGET_URL = "https://www.jio.com/selfcare/choice-number/?action=preferred-number"

# File Paths
OUTPUT_DIRECTORIES = {
    "screenshots": "screenshots",
    "page_sources": "page_sources",
    "logs": "logs",
    "data": "data"
}

# File Names
FILE_NAMES = {
    "log_file": "jio_automation.log",
    "excel_file": "jio_automation_data.xlsx",
    "config_file": "automation_config.json"
}

# Logging Configuration
LOGGING_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(levelname)s - %(message)s",
    "date_format": "%Y-%m-%d %H:%M:%S"
}

# Automation Settings
AUTOMATION_SETTINGS = {
    "take_screenshots": True,
    "save_page_source": True,
    "export_to_excel": True,
    "wait_after_load": 3,  # seconds
    "retry_attempts": 3
}

# Chrome Options
CHROME_OPTIONS = [
    "--no-sandbox",
    "--disable-dev-shm-usage",
    "--disable-gpu",
    "--disable-extensions",
    "--disable-plugins",
    "--disable-images",  # Optional: disable images for faster loading
    "--disable-javascript",  # Optional: disable JavaScript if not needed
]

# Wait Conditions
WAIT_CONDITIONS = {
    "page_load": "presence_of_element_located",
    "element_clickable": "element_to_be_clickable",
    "element_visible": "visibility_of_element_located"
}

# Data Collection Settings
DATA_COLLECTION = {
    "collect_forms": True,
    "collect_inputs": True,
    "collect_buttons": True,
    "collect_links": True,
    "collect_text": False  # Set to True if you want to collect page text
}

# Error Handling
ERROR_HANDLING = {
    "max_retries": 3,
    "retry_delay": 5,  # seconds
    "continue_on_error": False
} 