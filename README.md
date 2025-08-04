# Jio Selfcare Choice Number Automation

This automation application is designed to interact with and analyze the Jio selfcare choice number page at [https://www.jio.com/selfcare/choice-number/?action=preferred-number](https://www.jio.com/selfcare/choice-number/?action=preferred-number).

## Features

### Basic Automation (`jio_automation.py`)
- **Page Navigation**: Automatically navigates to the target URL
- **Screenshot Capture**: Takes screenshots at different stages
- **Page Source Analysis**: Saves HTML source for analysis
- **Data Export**: Exports page information to Excel format
- **Logging**: Comprehensive logging system for debugging

### Advanced Automation (`advanced_automation.py`)
- **Element Extraction**: Detailed extraction of forms, inputs, buttons, and links
- **Page Structure Analysis**: Uses BeautifulSoup for comprehensive HTML analysis
- **Retry Logic**: Robust error handling with retry mechanisms
- **Comprehensive Reporting**: Generates JSON and Excel reports
- **Configurable Settings**: All settings managed through `config.py`

### Token Extraction (`token_extraction.py`)
- **Authentication Token Extraction**: Extract tokens from cookies, localStorage, sessionStorage
- **Network Request Monitoring**: Capture API requests and responses containing tokens
- **Page Source Analysis**: Scan page source for token patterns
- **Comprehensive Token Storage**: Save all extracted tokens in JSON format
- **Token Reports**: Generate detailed Excel reports with token information
- **Screenshots**: Capture page state before and after token extraction
- **Network Logging**: Monitor all network activity for authentication requests

## Installation

### Prerequisites
- Python 3.7 or higher
- Google Chrome browser
- Windows 10/11 (tested on Windows 10.0.22631)

### Setup Instructions

1. **Clone or download the project files**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify Chrome browser is installed**

4. **Create necessary directories** (automatically created by the script):
   - `screenshots/` - For captured screenshots
   - `page_sources/` - For saved HTML pages
   - `logs/` - For log files
   - `data/` - For reports and data exports

## Usage

### Basic Automation

Run the basic automation script:
```bash
python jio_automation.py
```

This will:
- Navigate to the Jio selfcare page
- Take screenshots
- Save page source
- Export basic data to Excel
- Generate logs

### Advanced Automation

Run the advanced automation script:
```bash
python advanced_automation.py
```

This will:
- Perform all basic automation tasks
- Extract detailed page elements
- Analyze page structure
- Generate comprehensive reports in JSON and Excel formats
- Provide detailed element analysis

### Token Extraction

Run the token extraction script:
```bash
python token_extraction.py
```

This will:
- Extract authentication tokens from cookies, localStorage, and sessionStorage
- Monitor network requests for API calls and tokens
- Scan page source for token patterns
- Generate comprehensive token reports in JSON and Excel formats
- Save all extracted tokens for API usage

## Configuration

Edit `config.py` to customize the automation behavior:

### Browser Settings
```python
BROWSER_SETTINGS = {
    "headless": False,  # Set to True for headless mode
    "window_size": "1920,1080",
    "timeout": 20,  # seconds
    "implicit_wait": 10  # seconds
}
```

### Automation Settings
```python
AUTOMATION_SETTINGS = {
    "take_screenshots": True,
    "save_page_source": True,
    "export_to_excel": True,
    "wait_after_load": 3,  # seconds
    "retry_attempts": 3
}
```

### Data Collection Settings
```python
DATA_COLLECTION = {
    "collect_forms": True,
    "collect_inputs": True,
    "collect_buttons": True,
    "collect_links": True,
    "collect_text": False
}
```

## Output Files

### Screenshots
- `screenshots/page_load_[timestamp].png` - Initial page load
- `screenshots/final_state_[timestamp].png` - Final page state

### Page Sources
- `page_sources/jio_page_[timestamp].html` - Complete HTML source

### Reports
- `data/report_[timestamp].json` - Comprehensive JSON report
- `data/elements_[timestamp].xlsx` - Detailed element analysis in Excel
- `data/token_report_[timestamp].xlsx` - Token extraction report

### Logs
- `logs/jio_automation.log` - Detailed execution logs
- `logs/token_extraction_[timestamp].log` - Token extraction logs

### Tokens
- `tokens/extracted_tokens_[timestamp].json` - All extracted tokens in JSON format

## File Structure

```
JIO/
├── requirements.txt          # Python dependencies
├── config.py                # Configuration settings
├── jio_automation.py        # Basic automation script
├── advanced_automation.py   # Advanced automation script
├── token_extraction.py      # Token extraction script
├── README.md               # This file
├── screenshots/            # Screenshot directory
├── page_sources/           # HTML source files
├── logs/                   # Log files
├── data/                   # Reports and data exports
└── tokens/                 # Extracted tokens
```

## Error Handling

The automation includes robust error handling:

- **Retry Logic**: Automatically retries failed operations
- **Timeout Handling**: Graceful handling of page load timeouts
- **Exception Logging**: Detailed error logging for debugging
- **Resource Cleanup**: Proper cleanup of browser resources

## Troubleshooting

### Common Issues

1. **ChromeDriver Issues**
   - The script automatically downloads the correct ChromeDriver version
   - Ensure Chrome browser is installed and up to date

2. **Page Load Timeouts**
   - Increase timeout values in `config.py`
   - Check internet connection
   - Verify the target URL is accessible

3. **Permission Errors**
   - Ensure write permissions for output directories
   - Run as administrator if needed

4. **Dependency Issues**
   - Reinstall dependencies: `pip install -r requirements.txt`
   - Update pip: `python -m pip install --upgrade pip`

### Debug Mode

Enable detailed logging by modifying the logging level in `config.py`:
```python
LOGGING_CONFIG = {
    "level": "DEBUG",  # Change from "INFO" to "DEBUG"
    "format": "%(asctime)s - %(levelname)s - %(message)s",
    "date_format": "%Y-%m-%d %H:%M:%S"
}
```

## Security Considerations

- The automation does not handle sensitive data
- No credentials are stored or transmitted
- All data is saved locally
- Consider using headless mode for production environments

## Performance Optimization

For better performance:

1. **Enable Headless Mode**: Set `"headless": True` in `BROWSER_SETTINGS`
2. **Disable Images**: Uncomment `"--disable-images"` in `CHROME_OPTIONS`
3. **Reduce Wait Times**: Adjust timeout values in configuration
4. **Disable JavaScript**: Uncomment `"--disable-javascript"` if not needed

## Contributing

To extend the automation:

1. Add new methods to the automation classes
2. Update configuration settings as needed
3. Test thoroughly before deployment
4. Update documentation

## License

This project is for educational and automation purposes. Please ensure compliance with Jio's terms of service when using this automation.

## Support

For issues or questions:
1. Check the logs in the `logs/` directory
2. Review the troubleshooting section
3. Verify configuration settings
4. Test with basic automation first

---

**Note**: This automation is designed for analysis and testing purposes. Always respect website terms of service and rate limiting policies. 