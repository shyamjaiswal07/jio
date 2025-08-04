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
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import pandas as pd
import os
from dotenv import load_dotenv
from bs4 import BeautifulSoup
import requests
from config import *

# Load environment variables
load_dotenv()

class AdvancedJioAutomation:
    def __init__(self, config=None):
        """
        Initialize the advanced Jio automation class
        
        Args:
            config (dict): Configuration dictionary
        """
        self.config = config or {}
        self.url = TARGET_URL
        self.driver = None
        self.wait = None
        self.setup_logging()
        self.setup_driver()
        self.create_directories()
        
    def create_directories(self):
        """Create necessary directories"""
        for directory in OUTPUT_DIRECTORIES.values():
            os.makedirs(directory, exist_ok=True)
            
    def setup_logging(self):
        """Setup logging configuration"""
        log_file = os.path.join(OUTPUT_DIRECTORIES["logs"], FILE_NAMES["log_file"])
        logging.basicConfig(
            level=getattr(logging, LOGGING_CONFIG["level"]),
            format=LOGGING_CONFIG["format"],
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
        
    def setup_driver(self):
        """Setup Chrome WebDriver with advanced options"""
        try:
            chrome_options = Options()
            
            if BROWSER_SETTINGS["headless"]:
                chrome_options.add_argument("--headless")
            
            # Add all chrome options from config
            for option in CHROME_OPTIONS:
                chrome_options.add_argument(option)
                
            chrome_options.add_argument(f"--window-size={BROWSER_SETTINGS['window_size']}")
            chrome_options.add_argument(f"--user-agent={BROWSER_SETTINGS['user_agent']}")
            
            # Setup ChromeDriver
            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            self.driver.implicitly_wait(BROWSER_SETTINGS["implicit_wait"])
            self.wait = WebDriverWait(self.driver, BROWSER_SETTINGS["timeout"])
            
            self.logger.info("Advanced Chrome WebDriver setup completed successfully")
            
        except Exception as e:
            self.logger.error(f"Failed to setup WebDriver: {str(e)}")
            raise
            
    def navigate_to_page(self):
        """Navigate to the Jio selfcare choice number page with retry logic"""
        max_retries = ERROR_HANDLING["max_retries"]
        
        for attempt in range(max_retries):
            try:
                self.logger.info(f"Navigating to: {self.url} (Attempt {attempt + 1}/{max_retries})")
                self.driver.get(self.url)
                
                # Wait for page to load
                self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
                self.logger.info("Page loaded successfully")
                
                # Take screenshot for verification
                if AUTOMATION_SETTINGS["take_screenshots"]:
                    self.take_screenshot("page_load")
                    
                return True
                
            except TimeoutException:
                self.logger.warning(f"Page load timeout on attempt {attempt + 1}")
                if attempt < max_retries - 1:
                    time.sleep(ERROR_HANDLING["retry_delay"])
                    continue
                else:
                    self.logger.error("All retry attempts failed")
                    raise
            except Exception as e:
                self.logger.error(f"Failed to navigate to page: {str(e)}")
                raise
                
    def take_screenshot(self, name):
        """Take a screenshot and save it"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = os.path.join(OUTPUT_DIRECTORIES["screenshots"], f"{name}_{timestamp}.png")
            
            self.driver.save_screenshot(filename)
            self.logger.info(f"Screenshot saved: {filename}")
            
        except Exception as e:
            self.logger.error(f"Failed to take screenshot: {str(e)}")
            
    def extract_page_elements(self):
        """Extract detailed information about page elements"""
        try:
            elements_info = {
                "forms": [],
                "inputs": [],
                "buttons": [],
                "links": [],
                "text_content": ""
            }
            
            # Extract forms
            if DATA_COLLECTION["collect_forms"]:
                forms = self.driver.find_elements(By.TAG_NAME, "form")
                for i, form in enumerate(forms):
                    form_info = {
                        "index": i,
                        "id": form.get_attribute("id"),
                        "class": form.get_attribute("class"),
                        "action": form.get_attribute("action"),
                        "method": form.get_attribute("method")
                    }
                    elements_info["forms"].append(form_info)
                    
            # Extract inputs
            if DATA_COLLECTION["collect_inputs"]:
                inputs = self.driver.find_elements(By.TAG_NAME, "input")
                for i, input_elem in enumerate(inputs):
                    input_info = {
                        "index": i,
                        "type": input_elem.get_attribute("type"),
                        "id": input_elem.get_attribute("id"),
                        "name": input_elem.get_attribute("name"),
                        "class": input_elem.get_attribute("class"),
                        "placeholder": input_elem.get_attribute("placeholder"),
                        "value": input_elem.get_attribute("value")
                    }
                    elements_info["inputs"].append(input_info)
                    
            # Extract buttons
            if DATA_COLLECTION["collect_buttons"]:
                buttons = self.driver.find_elements(By.TAG_NAME, "button")
                for i, button in enumerate(buttons):
                    button_info = {
                        "index": i,
                        "id": button.get_attribute("id"),
                        "class": button.get_attribute("class"),
                        "text": button.text,
                        "type": button.get_attribute("type")
                    }
                    elements_info["buttons"].append(button_info)
                    
            # Extract links
            if DATA_COLLECTION["collect_links"]:
                links = self.driver.find_elements(By.TAG_NAME, "a")
                for i, link in enumerate(links):
                    link_info = {
                        "index": i,
                        "href": link.get_attribute("href"),
                        "text": link.text,
                        "id": link.get_attribute("id"),
                        "class": link.get_attribute("class")
                    }
                    elements_info["links"].append(link_info)
                    
            # Extract text content
            if DATA_COLLECTION["collect_text"]:
                elements_info["text_content"] = self.driver.find_element(By.TAG_NAME, "body").text
                
            self.logger.info("Page elements extracted successfully")
            return elements_info
            
        except Exception as e:
            self.logger.error(f"Failed to extract page elements: {str(e)}")
            raise
            
    def analyze_page_structure(self):
        """Analyze the page structure using BeautifulSoup"""
        try:
            soup = BeautifulSoup(self.driver.page_source, 'html.parser')
            
            analysis = {
                "title": soup.title.string if soup.title else "No title",
                "meta_tags": [],
                "headings": [],
                "images": [],
                "scripts": [],
                "stylesheets": []
            }
            
            # Extract meta tags
            for meta in soup.find_all("meta"):
                analysis["meta_tags"].append({
                    "name": meta.get("name"),
                    "content": meta.get("content"),
                    "property": meta.get("property")
                })
                
            # Extract headings
            for heading in soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"]):
                analysis["headings"].append({
                    "tag": heading.name,
                    "text": heading.get_text(strip=True),
                    "id": heading.get("id"),
                    "class": heading.get("class")
                })
                
            # Extract images
            for img in soup.find_all("img"):
                analysis["images"].append({
                    "src": img.get("src"),
                    "alt": img.get("alt"),
                    "id": img.get("id"),
                    "class": img.get("class")
                })
                
            # Extract scripts
            for script in soup.find_all("script"):
                analysis["scripts"].append({
                    "src": script.get("src"),
                    "type": script.get("type"),
                    "content": script.string[:100] if script.string else None
                })
                
            # Extract stylesheets
            for link in soup.find_all("link", rel="stylesheet"):
                analysis["stylesheets"].append({
                    "href": link.get("href"),
                    "type": link.get("type")
                })
                
            self.logger.info("Page structure analysis completed")
            return analysis
            
        except Exception as e:
            self.logger.error(f"Failed to analyze page structure: {str(e)}")
            raise
            
    def save_page_source(self):
        """Save the page source for analysis"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = os.path.join(OUTPUT_DIRECTORIES["page_sources"], f"jio_page_{timestamp}.html")
            
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(self.driver.page_source)
                
            self.logger.info(f"Page source saved: {filename}")
            return filename
            
        except Exception as e:
            self.logger.error(f"Failed to save page source: {str(e)}")
            raise
            
    def generate_report(self, page_info, elements_info, structure_analysis):
        """Generate a comprehensive report"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            report = {
                "timestamp": timestamp,
                "url": self.url,
                "page_info": page_info,
                "elements_summary": {
                    "forms_count": len(elements_info["forms"]),
                    "inputs_count": len(elements_info["inputs"]),
                    "buttons_count": len(elements_info["buttons"]),
                    "links_count": len(elements_info["links"])
                },
                "structure_analysis": structure_analysis,
                "automation_settings": AUTOMATION_SETTINGS
            }
            
            # Save as JSON
            json_filename = os.path.join(OUTPUT_DIRECTORIES["data"], f"report_{timestamp}.json")
            with open(json_filename, 'w', encoding='utf-8') as f:
                json.dump(report, f, indent=2, ensure_ascii=False)
                
            # Save detailed elements as Excel
            excel_filename = os.path.join(OUTPUT_DIRECTORIES["data"], f"elements_{timestamp}.xlsx")
            with pd.ExcelWriter(excel_filename, engine='openpyxl') as writer:
                pd.DataFrame(elements_info["forms"]).to_excel(writer, sheet_name="Forms", index=False)
                pd.DataFrame(elements_info["inputs"]).to_excel(writer, sheet_name="Inputs", index=False)
                pd.DataFrame(elements_info["buttons"]).to_excel(writer, sheet_name="Buttons", index=False)
                pd.DataFrame(elements_info["links"]).to_excel(writer, sheet_name="Links", index=False)
                
            self.logger.info(f"Report generated: {json_filename}")
            self.logger.info(f"Elements data saved: {excel_filename}")
            
            return report
            
        except Exception as e:
            self.logger.error(f"Failed to generate report: {str(e)}")
            raise
            
    def close(self):
        """Close the WebDriver"""
        if self.driver:
            self.driver.quit()
            self.logger.info("WebDriver closed successfully")
            
    def run_advanced_automation(self):
        """Main advanced automation workflow"""
        try:
            self.logger.info("Starting advanced Jio automation process")
            
            # Navigate to the page
            self.navigate_to_page()
            
            # Wait for dynamic content
            time.sleep(AUTOMATION_SETTINGS["wait_after_load"])
            
            # Get basic page information
            page_info = {
                "title": self.driver.title,
                "url": self.driver.current_url,
                "timestamp": datetime.now().isoformat()
            }
            
            # Extract page elements
            elements_info = self.extract_page_elements()
            
            # Analyze page structure
            structure_analysis = self.analyze_page_structure()
            
            # Save page source
            if AUTOMATION_SETTINGS["save_page_source"]:
                self.save_page_source()
                
            # Take final screenshot
            if AUTOMATION_SETTINGS["take_screenshots"]:
                self.take_screenshot("final_state")
                
            # Generate comprehensive report
            report = self.generate_report(page_info, elements_info, structure_analysis)
            
            # Log summary
            self.logger.info("Advanced automation completed successfully")
            self.logger.info(f"Page Title: {page_info['title']}")
            self.logger.info(f"Forms found: {len(elements_info['forms'])}")
            self.logger.info(f"Input fields: {len(elements_info['inputs'])}")
            self.logger.info(f"Buttons: {len(elements_info['buttons'])}")
            self.logger.info(f"Links: {len(elements_info['links'])}")
            
            return report
            
        except Exception as e:
            self.logger.error(f"Advanced automation failed: {str(e)}")
            raise
        finally:
            self.close()

def main():
    """Main function to run the advanced automation"""
    try:
        # Create advanced automation instance
        automation = AdvancedJioAutomation()
        
        # Run the automation
        result = automation.run_advanced_automation()
        
        print("Advanced automation completed successfully!")
        print(f"Reports saved to: {OUTPUT_DIRECTORIES['data']}/")
        print(f"Screenshots saved to: {OUTPUT_DIRECTORIES['screenshots']}/")
        print(f"Page sources saved to: {OUTPUT_DIRECTORIES['page_sources']}/")
        print(f"Logs saved to: {OUTPUT_DIRECTORIES['logs']}/")
        
    except Exception as e:
        print(f"Advanced automation failed: {str(e)}")
        logging.error(f"Main execution failed: {str(e)}")

if __name__ == "__main__":
    main() 