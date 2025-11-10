from django.core.management.base import BaseCommand
from grants.models import Grant
from scrapers.fundsforngos_scraper import scrape as scrape_fundsforngos
from scrapers.helloalice_scraper import scrape as scrape_helloalice
from scrapers.sba_scraper import scrape as scrape_sba
from scrapers.grantsgov_scraper import scrape as scrape_grantsgov


class Command(BaseCommand):
    help = 'Populate database with dummy grant data from scrapers'

    def handle(self, *args, **options):
        self.stdout.write('Starting to populate database with grant data...')
        
        # Clear existing grants
        Grant.objects.all().delete()
        self.stdout.write('Cleared existing grants.')
        
        # Scrape data from all sources
        scrapers = [
            ('FundsforNGOs', scrape_fundsforngos),
            ('HelloAlice', scrape_helloalice),
            ('SBA.gov', scrape_sba),
            ('Grants.gov', scrape_grantsgov),
        ]
        
        total_grants = 0
        
        for source_name, scraper_func in scrapers:
            self.stdout.write(f'Scraping from {source_name}...')
            try:
                grants_data = scraper_func()
                for grant_data in grants_data:
                    Grant.objects.create(
                        title=grant_data['title'],
                        source=source_name,
                        link=grant_data['link'],
                        description=grant_data['description'],
                        deadline=grant_data.get('deadline'),
                        funding_amount=grant_data.get('funding_amount'),
                        eligibility=grant_data['eligibility'],
                        recipient_type=grant_data['recipient_type']
                    )
                    total_grants += 1
                self.stdout.write(f'Added {len(grants_data)} grants from {source_name}')
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'Error scraping from {source_name}: {str(e)}')
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully populated database with {total_grants} grants!')
        )

