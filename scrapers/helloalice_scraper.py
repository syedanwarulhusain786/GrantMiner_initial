"""
HelloAlice Scraper Module
This module contains functions to scrape grant data from HelloAlice website.
"""

import requests
from datetime import datetime, timedelta
import random


def scrape():
    """
    Scrape grant data from HelloAlice website.
    Returns a list of dictionaries containing grant information.
    """
    # Dummy data for development/testing
    dummy_grants = [
        {
            'title': 'Small Business Innovation Grant',
            'link': 'https://www.helloalice.com/small-business-innovation-grant',
            'description': 'Funding for innovative small businesses looking to scale their operations and impact.',
            'deadline': (datetime.now() + timedelta(days=25)).strftime('%Y-%m-%d'),
            'funding_amount': '$10,000 - $50,000',
            'eligibility': 'Small businesses with annual revenue under $1M',
            'recipient_type': 'Small Businesses'
        },
        {
            'title': 'Women-Owned Business Accelerator Fund',
            'link': 'https://www.helloalice.com/women-owned-business-accelerator',
            'description': 'Supporting women entrepreneurs with funding and mentorship opportunities.',
            'deadline': (datetime.now() + timedelta(days=40)).strftime('%Y-%m-%d'),
            'funding_amount': '$5,000 - $25,000',
            'eligibility': 'Women-owned businesses with innovative products or services',
            'recipient_type': 'Women-Owned Businesses'
        },
        {
            'title': 'Minority Business Development Grant',
            'link': 'https://www.helloalice.com/minority-business-development',
            'description': 'Funding specifically designed to support minority-owned businesses and entrepreneurs.',
            'deadline': (datetime.now() + timedelta(days=35)).strftime('%Y-%m-%d'),
            'funding_amount': '$15,000 - $40,000',
            'eligibility': 'Minority-owned businesses with growth potential',
            'recipient_type': 'Minority-Owned Businesses'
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

