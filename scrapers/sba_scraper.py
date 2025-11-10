"""
SBA.gov Scraper Module
This module contains functions to scrape grant data from SBA.gov website.
"""

import requests
from datetime import datetime, timedelta
import random


def scrape():
    """
    Scrape grant data from SBA.gov website.
    Returns a list of dictionaries containing grant information.
    """
    # Dummy data for development/testing
    dummy_grants = [
        {
            'title': 'Small Business Innovation Research (SBIR) Grant',
            'link': 'https://www.sba.gov/sbir-grant-program',
            'description': 'Federal grant program that provides funding for small businesses to engage in research and development.',
            'deadline': (datetime.now() + timedelta(days=50)).strftime('%Y-%m-%d'),
            'funding_amount': '$150,000 - $1,000,000',
            'eligibility': 'Small businesses with 500 or fewer employees',
            'recipient_type': 'Small Businesses'
        },
        {
            'title': 'Small Business Technology Transfer (STTR) Program',
            'link': 'https://www.sba.gov/sttr-program',
            'description': 'Funding program that connects small businesses with research institutions for technology transfer.',
            'deadline': (datetime.now() + timedelta(days=55)).strftime('%Y-%m-%d'),
            'funding_amount': '$100,000 - $750,000',
            'eligibility': 'Small businesses partnering with research institutions',
            'recipient_type': 'Small Businesses & Research Institutions'
        },
        {
            'title': 'Community Advantage Loan Program',
            'link': 'https://www.sba.gov/community-advantage-loan',
            'description': 'Loan program designed to increase access to capital for small businesses in underserved communities.',
            'deadline': (datetime.now() + timedelta(days=20)).strftime('%Y-%m-%d'),
            'funding_amount': '$50,000 - $250,000',
            'eligibility': 'Small businesses in underserved communities',
            'recipient_type': 'Small Businesses'
        }
    ]
    
    return dummy_grants


def get_grant_details(grant_url):
    """
    Get detailed information about a specific grant.
    
    Args:
        grant_url (str): URL of the grant to get details for
        
    Returns:
        dict: Detailed grant information
    """
    # Placeholder for actual scraping logic
    return {
        'title': 'Detailed Grant Information',
        'description': 'This would contain detailed information scraped from the grant page.',
        'requirements': 'Detailed requirements and application process.',
        'contact_info': 'Contact information for the grant provider.'
    }

