import os
import json
import time
import logging
from datetime import datetime
from typing import Dict, Any, Optional

import requests
from dotenv import load_dotenv

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

class WebsiteMonitor:
    def __init__(self, target_url: str):
        """Initialize the website monitor with target URL."""
        self.target_url = target_url
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'VoloPoller/1.0',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        })

    def check_website(self) -> Dict[str, Any]:
        """Check the target website and return metrics."""
        start_time = time.time()
        
        try:
            response = self.session.get(
                self.target_url,
                timeout=10,
                allow_redirects=True,
                verify=True
            )
            response_time = time.time() - start_time
            
            return {
                'status': 'success',
                'url': self.target_url,
                'status_code': response.status_code,
                'response_time': round(response_time, 3),  # seconds with ms precision
                'timestamp': datetime.utcnow().isoformat(),
                'content_length': len(response.content)
            }
            
        except requests.RequestException as e:
            return {
                'status': 'error',
                'url': self.target_url,
                'error': str(e),
                'timestamp': datetime.utcnow().isoformat()
            }

def lambda_handler(event=None, context=None) -> Dict[str, Any]:
    """AWS Lambda handler function."""
    # Get configuration from environment variables
    target_website = "https://volosports.com/discover?cityName=San%20Diego&subView=DAILY&view=SPORTS&sportNames%5B0%5D=Soccer"
    if not target_website:
        error_msg = 'TARGET_WEBSITE environment variable is not set'
        logger.error(error_msg)
        return {'status': 'error', 'message': error_msg}
    
    # Initialize and run website monitor
    monitor = WebsiteMonitor(target_website)
    result = monitor.check_website()
    
    # Log the result
    logger.info(f'Website check result: {json.dumps(result, indent=2)}')
    
    # For AWS Lambda, return the result
    return {
        'statusCode': 200,
        'body': json.dumps(result)
    }

def main():
    """Run the website monitor locally."""
    target_website = os.getenv('TARGET_WEBSITE')
    if not target_website:
        print("Error: TARGET_WEBSITE environment variable is not set")
        return
        
    monitor = WebsiteMonitor(target_website)
    
    try:
        while True:
            result = monitor.check_website()
            print(f"[{result['timestamp']}] Status: {result.get('status_code', 'N/A')} | "
                  f"Time: {result.get('response_time', 0):.3f}s | "
                  f"Size: {result.get('content_length', 0)} bytes")
            time.sleep(600)  # Check every 10 minutes
    except KeyboardInterrupt:
        print("\nMonitoring stopped by user")

if __name__ == "__main__":
    main()
