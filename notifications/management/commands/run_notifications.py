from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from grants.models import Grant
from notifications.services import EmailNotificationService, GrantMatchingService
import logging

logger = logging.getLogger(__name__)

# Try to import scrapers, but don't fail if they don't exist
try:
    from scrapers.fundsforngos_scraper import FundsforNGOsScraper
    FUNDS_FOR_NGOS_AVAILABLE = True
except ImportError:
    FUNDS_FOR_NGOS_AVAILABLE = False

try:
    from scrapers.grantsgov_scraper import GrantsGovScraper
    GRANTS_GOV_AVAILABLE = True
except ImportError:
    GRANTS_GOV_AVAILABLE = False

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = 'Run grant scraping, matching, and email notifications'

    def add_arguments(self, parser):
        parser.add_argument(
            '--scrape-only',
            action='store_true',
            help='Only run scraping, skip matching and notifications',
        )
        parser.add_argument(
            '--match-only',
            action='store_true',
            help='Only run matching and notifications, skip scraping',
        )
        parser.add_argument(
            '--weekly-summary',
            action='store_true',
            help='Send weekly summary emails to all users',
        )

    def handle(self, *args, **options):
        self.stdout.write(
            self.style.SUCCESS('🚀 Starting Grant Matcher Cron Job...')
        )
        
        # Initialize services
        email_service = EmailNotificationService()
        matching_service = GrantMatchingService()
        
        try:
            if options['weekly_summary']:
                self.send_weekly_summaries(email_service)
            elif options['scrape_only']:
                self.scrape_grants()
            elif options['match_only']:
                self.run_matching_and_notifications(email_service, matching_service)
            else:
                # Run full pipeline
                self.scrape_grants()
                self.run_matching_and_notifications(email_service, matching_service)
                
            self.stdout.write(
                self.style.SUCCESS('✅ Cron job completed successfully!')
            )
            
        except Exception as e:
            logger.error(f"Cron job failed: {str(e)}")
            self.stdout.write(
                self.style.ERROR(f'❌ Cron job failed: {str(e)}')
            )

    def scrape_grants(self):
        """Scrape grants from all sources"""
        self.stdout.write('📡 Scraping grants from all sources...')
        
        scrapers = []
        if FUNDS_FOR_NGOS_AVAILABLE:
            scrapers.append(FundsforNGOsScraper())
        if GRANTS_GOV_AVAILABLE:
            scrapers.append(GrantsGovScraper())
        
        if not scrapers:
            self.stdout.write(
                self.style.WARNING('⚠️ No scrapers available. Skipping scraping.')
            )
            return
        
        total_scraped = 0
        for scraper in scrapers:
            try:
                count = scraper.scrape_and_save()
                total_scraped += count
                self.stdout.write(
                    self.style.SUCCESS(f'✅ {scraper.__class__.__name__}: {count} grants')
                )
            except Exception as e:
                logger.error(f"Scraper {scraper.__class__.__name__} failed: {str(e)}")
                self.stdout.write(
                    self.style.ERROR(f'❌ {scraper.__class__.__name__}: {str(e)}')
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'📊 Total grants scraped: {total_scraped}')
        )

    def run_matching_and_notifications(self, email_service, matching_service):
        """Run matching algorithm and send notifications"""
        self.stdout.write('🎯 Running grant matching and notifications...')
        
        # Get all users with profiles
        users = User.objects.filter(profile__isnull=False)
        total_notifications = 0
        
        for user in users:
            try:
                # Find new matches for user
                matches = matching_service.find_matches_for_user(user)
                
                if matches:
                    self.stdout.write(
                        f'👤 {user.username}: {len(matches)} new matches found'
                    )
                    
                    # Send notifications for each match
                    for match in matches:
                        if email_service.send_grant_match_notification(user, match.grant, match):
                            total_notifications += 1
                            
            except Exception as e:
                logger.error(f"Failed to process user {user.username}: {str(e)}")
                self.stdout.write(
                    self.style.ERROR(f'❌ User {user.username}: {str(e)}')
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'📧 Total notifications sent: {total_notifications}')
        )

    def send_weekly_summaries(self, email_service):
        """Send weekly summary emails to all users"""
        self.stdout.write('📊 Sending weekly summaries...')
        
        users = User.objects.filter(
            profile__isnull=False,
            notificationpreferences__weekly_summaries=True
        )
        
        total_sent = 0
        for user in users:
            try:
                if email_service.send_weekly_summary(user):
                    total_sent += 1
                    self.stdout.write(f'📧 Weekly summary sent to {user.username}')
                    
            except Exception as e:
                logger.error(f"Failed to send weekly summary to {user.username}: {str(e)}")
                self.stdout.write(
                    self.style.ERROR(f'❌ {user.username}: {str(e)}')
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'📊 Weekly summaries sent: {total_sent}')
        )
