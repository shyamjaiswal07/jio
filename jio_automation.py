import time
import json
import logging
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import pandas as pd
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class JioAutomation:
    def __init__(self, headless=False):
        """
        Initialize the Jio automation class
        
        Args:
            headless (bool): Run browser in headless mode
        """
        self.url = "https://www.jio.com/selfcare/choice-number/?action=preferred-number"
        self.driver = None
        self.wait = None
        self.setup_logging()
        self.setup_driver(headless)
        
    def setup_logging(self):
        """Setup logging configuration"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('jio_automation.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
        
    def setup_driver(self, headless=False):
        """Setup Chrome WebDriver with appropriate options"""
        try:
            chrome_options = Options()
            
            if headless:
                chrome_options.add_argument("--headless")
            
            # Additional options for better automation
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--disable-gpu")
            chrome_options.add_argument("--window-size=1920,1080")
            chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
            
            # Setup ChromeDriver
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            self.wait = WebDriverWait(self.driver, 20)
            
            self.logger.info("Chrome WebDriver setup completed successfully")
            
        except Exception as e:
            self.logger.error(f"Failed to setup WebDriver: {str(e)}")
            raise
            
    def navigate_to_page(self):
        """Navigate to the Jio selfcare choice number page"""
        try:
            self.logger.info(f"Navigating to: {self.url}")
            self.driver.get(self.url)
            
            # Wait for page to load
            self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
            self.logger.info("Page loaded successfully")
            
            # Take screenshot for verification
            self.take_screenshot("page_load")
            
        except TimeoutException:
            self.logger.error("Page load timeout")
            raise
        except Exception as e:
            self.logger.error(f"Failed to navigate to page: {str(e)}")
            raise
            
    def take_screenshot(self, name):
        """Take a screenshot and save it"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"screenshots/{name}_{timestamp}.png"
            
            # Create screenshots directory if it doesn't exist
            os.makedirs("screenshots", exist_ok=True)
            
            self.driver.save_screenshot(filename)
            self.logger.info(f"Screenshot saved: {filename}")
            
        except Exception as e:
            self.logger.error(f"Failed to take screenshot: {str(e)}")
            
    def get_page_info(self):
        """Extract information from the page"""
        try:
            page_info = {
                "title": self.driver.title,
                "url": self.driver.current_url,
                "timestamp": datetime.now().isoformat()
            }
            
            # Get page source for analysis
            page_source = self.driver.page_source
            
            # Look for specific elements
            try:
                # Check for forms
                forms = self.driver.find_elements(By.TAG_NAME, "form")
                page_info["forms_count"] = len(forms)
                
                # Check for input fields
                inputs = self.driver.find_elements(By.TAG_NAME, "input")
                page_info["inputs_count"] = len(inputs)
                
                # Check for buttons
                buttons = self.driver.find_elements(By.TAG_NAME, "button")
                page_info["buttons_count"] = len(buttons)
                
            except Exception as e:
                self.logger.warning(f"Error extracting page elements: {str(e)}")
                
            self.logger.info("Page information extracted successfully")
            return page_info
            
        except Exception as e:
            self.logger.error(f"Failed to get page info: {str(e)}")
            raise
            
    def save_page_source(self):
        """Save the page source for analysis"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"page_sources/jio_page_{timestamp}.html"
            
            # Create directory if it doesn't exist
            os.makedirs("page_sources", exist_ok=True)
            
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(self.driver.page_source)
                
            self.logger.info(f"Page source saved: {filename}")
            
        except Exception as e:
            self.logger.error(f"Failed to save page source: {str(e)}")
            
    def export_data_to_excel(self, data, filename="jio_automation_data.xlsx"):
        """Export data to Excel file"""
        try:
            df = pd.DataFrame([data])
            df.to_excel(filename, index=False)
            self.logger.info(f"Data exported to Excel: {filename}")
            
        except Exception as e:
            self.logger.error(f"Failed to export data to Excel: {str(e)}")
            
    def close(self):
        """Close the WebDriver"""
        if self.driver:
            self.driver.quit()
            self.logger.info("WebDriver closed successfully")
            
    def run_automation(self):
        """Main automation workflow"""
        try:
            self.logger.info("Starting Jio automation process")
            
            # Navigate to the page
            self.navigate_to_page()
            
            # Wait a moment for any dynamic content
            time.sleep(3)
            
            # Get page information
            page_info = self.get_page_info()
            
            # Save page source
            self.save_page_source()
            
            # Take another screenshot
            self.take_screenshot("final_state")
            
            # Export data
            self.export_data_to_excel(page_info)
            
            # Log summary
            self.logger.info("Automation completed successfully")
            self.logger.info(f"Page Title: {page_info.get('title', 'N/A')}")
            self.logger.info(f"Forms found: {page_info.get('forms_count', 0)}")
            self.logger.info(f"Input fields: {page_info.get('inputs_count', 0)}")
            self.logger.info(f"Buttons: {page_info.get('buttons_count', 0)}")
            
            return page_info
            
        except Exception as e:
            self.logger.error(f"Automation failed: {str(e)}")
            raise
        finally:
            self.close()

def main():
    """Main function to run the automation"""
    try:
        # Create automation instance
        automation = JioAutomation(headless=True)  # Set to True for headless mode
        
        # Run the automation
        result = automation.run_automation()
        
        print("Automation completed successfully!")
        print(f"Results saved to: jio_automation_data.xlsx")
        print(f"Screenshots saved to: screenshots/")
        print(f"Page sources saved to: page_sources/")
        
    except Exception as e:
        print(f"Automation failed: {str(e)}")
        logging.error(f"Main execution failed: {str(e)}")

if __name__ == "__main__":
    main() 