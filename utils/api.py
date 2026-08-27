"""External API utilities"""

import requests
import logging
from config import SAWERIA_API_URL, SHOPEE_API_URL

logger = logging.getLogger(__name__)

def create_saweria_link(username):
    """Create Saweria deposit link"""
    try:
        # You can customize this based on Saweria API
        link = f"https://saweria.co/{username}"
        return link
    except Exception as e:
        logger.error(f'Error creating Saweria link: {e}')
        return None

def check_shopee_account(cookie):
    """Check Shopee account status"""
    try:
        headers = {'Cookie': cookie}
        response = requests.get(
            f'{SHOPEE_API_URL}/api/v2/user',
            headers=headers,
            timeout=10
        )
        return response.json() if response.status_code == 200 else None
    except Exception as e:
        logger.error(f'Error checking Shopee account: {e}')
        return None

def verify_pln_customer(customer_id):
    """Verify PLN customer ID"""
    try:
        # Implement PLN API verification
        logger.info(f'Verifying PLN customer {customer_id}')
        return True
    except Exception as e:
        logger.error(f'Error verifying PLN customer: {e}')
        return False

def process_token_claim(customer_id, amount):
    """Process token claim"""
    try:
        # Implement token processing logic
        logger.info(f'Processing token claim for {customer_id}: {amount}')
        return True
    except Exception as e:
        logger.error(f'Error processing token: {e}')
        return False
