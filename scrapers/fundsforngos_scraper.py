"""
FundsforNGOs Scraper Module
This module contains functions to scrape grant data from FundsforNGOs website.
"""

import requests
from datetime import datetime, timedelta
import random


def scrape():
    """
    Scrape grant data from FundsforNGOs website.
    Returns a list of dictionaries containing grant information.
    """
    # Dummy data for development/testing
    dummy_grants = [
        {
            'title': 'Community Development Grant for NGOs',
            'link': 'https://www.fundsforngos.org/community-development-grant',
            'description': 'This grant supports community development initiatives focused on education, healthcare, and economic development in underserved areas.',
            'deadline': (datetime.now() + timedelta(days=30)).strftime('%Y-%m-%d'),
            'funding_amount': '$50,000 - $100,000',
            'eligibility': 'Registered NGOs with 2+ years of experience in community development',
            'recipient_type': 'Non-profit Organizations'
        },
        {
            'title': 'Environmental Conservation Fund',
            'link': 'https://www.fundsforngos.org/environmental-conservation-fund',
            'description': 'Funding for projects that promote environmental conservation, biodiversity protection, and sustainable development practices.',
            'deadline': (datetime.now() + timedelta(days=45)).strftime('%Y-%m-%d'),
            'funding_amount': '$25,000 - $75,000',
            'eligibility': 'Environmental NGOs with proven track record in conservation projects',
            'recipient_type': 'Environmental Organizations'
        },
        {
            'title': 'Women Empowerment Initiative Grant',
            'link': 'https://www.fundsforngos.org/women-empowerment-initiative',
            'description': 'Supporting programs that empower women through education, skills training, and economic opportunities.',
            'deadline': (datetime.now() + timedelta(days=60)).strftime('%Y-%m-%d'),
            'funding_amount': '$30,000 - $80,000',
            'eligibility': 'Organizations working on women empowerment with at least 1 year of experience',
            'recipient_type': 'Women-focused NGOs'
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

