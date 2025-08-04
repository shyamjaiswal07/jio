import time
import json
import logging
from datetime import datetime
import os
import requests
import re

def setup_logging():
    """Setup logging configuration"""
    os.makedirs("logs", exist_ok=True)
    log_filename = f"logs/simple_token_extraction_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_filename),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)

def create_directories():
    """Create necessary directories"""
    directories = ["logs", "screenshots", "data", "tokens"]
    for directory in directories:
        os.makedirs(directory, exist_ok=True)

def extract_tokens_from_requests():
    """Extract tokens using requests library"""
    logger = logging.getLogger(__name__)
    url = "https://www.jio.com/selfcare/choice-number/?action=preferred-number"
    
    tokens = {
        'cookies': {},
        'headers': {},
        'page_tokens': {},
        'network_requests': []
    }
    
    try:
        logger.info(f"Making request to: {url}")
        
        # Set up headers to mimic a real browser
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }
        
        # Make the request
        response = requests.get(url, headers=headers, timeout=30)
        logger.info(f"Response status: {response.status_code}")
        
        # Extract cookies
        for cookie in response.cookies:
            tokens['cookies'][cookie.name] = {
                'value': cookie.value,
                'domain': cookie.domain,
                'path': cookie.path,
                'secure': cookie.secure,
                'expires': cookie.expires
            }
        
        # Extract response headers
        for header_name, header_value in response.headers.items():
            tokens['headers'][header_name] = header_value
        
        # Extract tokens from page content
        page_content = response.text
        tokens['page_tokens'] = extract_token_patterns(page_content)
        
        logger.info(f"Extracted {len(tokens['cookies'])} cookies")
        logger.info(f"Extracted {len(tokens['headers'])} headers")
        logger.info(f"Found {len(tokens['page_tokens'])} token patterns")
        
        return tokens
        
    except Exception as e:
        logger.error(f"Error extracting tokens: {str(e)}")
        return tokens

def extract_token_patterns(content):
    """Extract token patterns from page content"""
    patterns = {
        'access_token': r'"access_token"\s*:\s*"([^"]+)"',
        'auth_token': r'"auth_token"\s*:\s*"([^"]+)"',
        'token': r'"token"\s*:\s*"([^"]+)"',
        'bearer': r'"bearer"\s*:\s*"([^"]+)"',
        'session_token': r'"session_token"\s*:\s*"([^"]+)"',
        'csrf_token': r'"csrf_token"\s*:\s*"([^"]+)"',
        'api_key': r'"api_key"\s*:\s*"([^"]+)"',
        'jwt': r'eyJ[A-Za-z0-9-_=]+\.[A-Za-z0-9-_=]+\.?[A-Za-z0-9-_.+/=]*',
        'url_token': r'token=([^&\s]+)',
        'url_access_token': r'access_token=([^&\s]+)',
        'url_auth_token': r'auth_token=([^&\s]+)',
    }
    
    found_tokens = {}
    
    for pattern_name, pattern in patterns.items():
        matches = re.findall(pattern, content, re.IGNORECASE)
        if matches:
            found_tokens[pattern_name] = matches
    
    return found_tokens

def save_tokens_to_file(tokens):
    """Save extracted tokens to JSON file"""
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"tokens/extracted_tokens_{timestamp}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(tokens, f, indent=2, ensure_ascii=False)
        
        print(f"Tokens saved to: {filename}")
        return filename
    except Exception as e:
        print(f"Error saving tokens: {str(e)}")
        return None

def generate_token_report(tokens):
    """Generate a simple token report"""
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Create summary
        summary = {
            'extraction_time': datetime.now().isoformat(),
            'total_cookies': len(tokens.get('cookies', {})),
            'total_headers': len(tokens.get('headers', {})),
            'total_token_patterns': len(tokens.get('page_tokens', {})),
            'cookies': list(tokens.get('cookies', {}).keys()),
            'token_patterns_found': list(tokens.get('page_tokens', {}).keys())
        }
        
        # Save summary
        summary_filename = f"data/token_summary_{timestamp}.json"
        with open(summary_filename, 'w', encoding='utf-8') as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)
        
        print(f"Token summary saved to: {summary_filename}")
        return summary_filename
    except Exception as e:
        print(f"Error generating report: {str(e)}")
        return None

def main():
    """Main function to run simple token extraction"""
    try:
        print("Starting Simple Token Extraction...")
        
        # Setup
        create_directories()
        logger = setup_logging()
        
        # Extract tokens
        tokens = extract_tokens_from_requests()
        
        # Save results
        save_tokens_to_file(tokens)
        generate_token_report(tokens)
        
        print("\nSimple Token Extraction completed!")
        print("Check the following directories for results:")
        print("   - tokens/ (JSON files with extracted tokens)")
        print("   - data/ (Token summary)")
        print("   - logs/ (Detailed logs)")
        
        # Print summary
        print(f"\nSummary:")
        print(f"   - Cookies found: {len(tokens.get('cookies', {}))}")
        print(f"   - Headers extracted: {len(tokens.get('headers', {}))}")
        print(f"   - Token patterns found: {len(tokens.get('page_tokens', {}))}")
        
        if tokens.get('page_tokens'):
            print(f"   - Token patterns: {list(tokens['page_tokens'].keys())}")
        
    except Exception as e:
        print(f"Error in main: {str(e)}")

if __name__ == "__main__":
    main() 