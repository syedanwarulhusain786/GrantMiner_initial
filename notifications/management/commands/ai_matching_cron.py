"""
Enhanced cron job command with AI-powered matching
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from grants.models import Grant
from notifications.services import EmailNotificationService
from notifications.ai_service import AdvancedMatchingService
import logging
import datetime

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

try:
    from scrapers.helloalice_scraper import HelloAliceScraper
    HELLO_ALICE_AVAILABLE = True
except ImportError:
    HELLO_ALICE_AVAILABLE = False

try:
    from scrapers.sba_scraper import SBAScraper
    SBA_AVAILABLE = True
except ImportError:
    SBA_AVAILABLE = False


class Command(BaseCommand):
    help = 'Enhanced AI-powered grant matching and notification system'

    def add_arguments(self, parser):
        parser.add_argument(
            '--scrape-only',
            action='store_true',
            help='Only run scraping, skip matching and notifications',
        )
        parser.add_argument(
            '--match-only',
            action='store_true',
            help='Only run AI matching and notifications, skip scraping',
        )
        parser.add_argument(
            '--weekly-summary',
            action='store_true',
            help='Send weekly summary emails to all users',
        )
        parser.add_argument(
            '--ai-enabled',
            action='store_true',
            default=True,
            help='Enable AI-powered matching (default: True)',
        )
        parser.add_argument(
            '--match-threshold',
            type=float,
            default=0.6,
            help='Minimum match score threshold (default: 0.6)',
        )
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help='Run without sending actual emails',
        )

    def handle(self, *args, **options):
        self.stdout.write(
            self.style.SUCCESS('Starting Enhanced AI Grant Matcher Cron Job...')
        )

        # Initialize services
        email_service = EmailNotificationService()
        ai_matching_service = AdvancedMatchingService()
        
        # Configuration
        ai_enabled = options['ai_enabled']
        match_threshold = options['match_threshold']
        dry_run = options['dry_run']
        
        if dry_run:
            self.stdout.write(
                self.style.WARNING('DRY RUN MODE - No emails will be sent')
            )

        try:
            if options['weekly_summary']:
                self.send_weekly_summaries(email_service, dry_run)
            elif options['scrape_only']:
                self.scrape_grants()
            elif options['match_only']:
                self.run_ai_matching_and_notifications(
                    email_service, ai_matching_service, ai_enabled, match_threshold, dry_run
                )
            else:
                # Run full pipeline
                self.scrape_grants()
                self.run_ai_matching_and_notifications(
                    email_service, ai_matching_service, ai_enabled, match_threshold, dry_run
                )

            self.stdout.write(
                self.style.SUCCESS('Enhanced cron job completed successfully!')
            )

        except Exception as e:
            logger.error(f"Enhanced cron job failed: {str(e)}")
            self.stdout.write(
                self.style.ERROR(f'Enhanced cron job failed: {str(e)}')
            )

    def scrape_grants(self):
        """Scrape grants from all sources"""
        self.stdout.write('Scraping grants from all sources...')

        scrapers = []
        if FUNDS_FOR_NGOS_AVAILABLE:
            scrapers.append(FundsforNGOsScraper())
        if GRANTS_GOV_AVAILABLE:
            scrapers.append(GrantsGovScraper())
        if HELLO_ALICE_AVAILABLE:
            scrapers.append(HelloAliceScraper())
        if SBA_AVAILABLE:
            scrapers.append(SBAScraper())

        if not scrapers:
            self.stdout.write(
                self.style.WARNING('No scrapers available. Skipping scraping.')
            )
            return

        total_scraped = 0
        for scraper in scrapers:
            try:
                count = scraper.scrape_and_save()
                total_scraped += count
                self.stdout.write(
                    self.style.SUCCESS(f'{scraper.__class__.__name__}: {count} grants')
                )
            except Exception as e:
                logger.error(f"Scraper {scraper.__class__.__name__} failed: {str(e)}")
                self.stdout.write(
                    self.style.ERROR(f'{scraper.__class__.__name__}: {str(e)}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'Total grants scraped: {total_scraped}')
        )

    def run_ai_matching_and_notifications(self, email_service, ai_matching_service, ai_enabled, match_threshold, dry_run):
        """Run AI-powered matching algorithm and send notifications"""
        self.stdout.write('Running AI-powered grant matching and notifications...')

        # Get all users with profiles
        users = User.objects.filter(profile__isnull=False)
        total_notifications = 0
        total_matches = 0

        for user in users:
            try:
                self.stdout.write(f'Processing user: {user.username}')
                
                if ai_enabled:
                    # Use AI-powered matching
                    matches_data = ai_matching_service.find_matches_for_user(user)
                    
                    if matches_data:
                        self.stdout.write(
                            f'AI found {len(matches_data)} high-quality matches for {user.username}'
                        )
                        
                        # Generate personalized notifications
                        notifications = ai_matching_service.generate_personalized_notifications(matches_data)
                        
                        # Send notifications
                        for notification_data in notifications:
                            match = notification_data['match']
                            recommendation = notification_data['recommendation']
                            
                            if not dry_run:
                                # Send AI-enhanced email notification
                                success = self.send_ai_enhanced_notification(
                                    email_service, user, match, recommendation
                                )
                                if success:
                                    total_notifications += 1
                            else:
                                self.stdout.write(
                                    f'[DRY RUN] Would send notification for: {match.grant.title}'
                                )
                                total_notifications += 1
                            
                            total_matches += 1
                    else:
                        self.stdout.write(f'No high-quality matches found for {user.username}')
                else:
                    # Fallback to basic matching
                    self.stdout.write(f'AI disabled, using basic matching for {user.username}')

            except Exception as e:
                logger.error(f"Failed to process user {user.username}: {str(e)}")
                self.stdout.write(
                    self.style.ERROR(f'User {user.username}: {str(e)}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'Total notifications sent: {total_notifications}')
        )
        self.stdout.write(
            self.style.SUCCESS(f'Total matches created: {total_matches}')
        )

    def send_ai_enhanced_notification(self, email_service, user, match, recommendation):
        """Send AI-enhanced email notification"""
        try:
            # Create enhanced subject line
            subject = recommendation.get('subject_line', f'New Grant Match: {match.grant.title}')
            
            # Enhanced email context
            context = {
                'user': user,
                'grant': match.grant,
                'match': match,
                'recommendation': recommendation,
                'ai_enhanced': True,
            }
            
            # Send the notification
            return email_service._send_email(
                user, 
                subject, 
                'emails/ai_enhanced_grant_match.html', 
                context
            )
            
        except Exception as e:
            logger.error(f"Failed to send AI-enhanced notification: {str(e)}")
            return False

    def send_weekly_summaries(self, email_service, dry_run):
        """Send weekly summary emails to all users"""
        self.stdout.write('Sending AI-enhanced weekly summaries...')

        users = User.objects.filter(
            profile__isnull=False,
            notificationpreferences__weekly_summaries=True
        )

        total_sent = 0
        for user in users:
            try:
                if not dry_run:
                    if email_service.send_weekly_summary(user):
                        total_sent += 1
                        self.stdout.write(f'Weekly summary sent to {user.username}')
                else:
                    self.stdout.write(f'[DRY RUN] Would send weekly summary to {user.username}')
                    total_sent += 1

            except Exception as e:
                logger.error(f"Failed to send weekly summary to {user.username}: {str(e)}")
                self.stdout.write(
                    self.style.ERROR(f'{user.username}: {str(e)}')
                )

        self.stdout.write(
            self.style.SUCCESS(f'Weekly summaries sent: {total_sent}')
        )