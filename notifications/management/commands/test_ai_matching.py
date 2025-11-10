"""
Test the AI matching system with dummy data
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from notifications.ai_service import AdvancedMatchingService
from notifications.services import EmailNotificationService
import logging

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = 'Test the AI matching system with comprehensive analysis'

    def add_arguments(self, parser):
        parser.add_argument(
            '--user',
            type=str,
            help='Test specific user by username',
        )
        parser.add_argument(
            '--all-users',
            action='store_true',
            help='Test all users with profiles',
        )
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help='Run without sending actual emails',
        )
        parser.add_argument(
            '--verbose',
            action='store_true',
            help='Show detailed output',
        )

    def handle(self, *args, **options):
        self.stdout.write(
            self.style.SUCCESS('Testing AI Matching System...')
        )

        # Initialize services
        ai_service = AdvancedMatchingService()
        email_service = EmailNotificationService()
        
        dry_run = options['dry_run']
        verbose = options['verbose']

        if dry_run:
            self.stdout.write(
                self.style.WARNING('DRY RUN MODE - No emails will be sent')
            )

        try:
            if options['user']:
                # Test specific user
                try:
                    user = User.objects.get(username=options['user'])
                    self.test_user_matching(user, ai_service, email_service, dry_run, verbose)
                except User.DoesNotExist:
                    self.stdout.write(
                        self.style.ERROR(f'User "{options["user"]}" not found')
                    )
                    return
            elif options['all_users']:
                # Test all users
                users = User.objects.filter(profile__isnull=False)
                self.stdout.write(f'Testing {users.count()} users...')
                
                total_matches = 0
                for user in users:
                    matches = self.test_user_matching(user, ai_service, email_service, dry_run, verbose)
                    total_matches += len(matches)
                
                self.stdout.write(
                    self.style.SUCCESS(f'Total matches found across all users: {total_matches}')
                )
            else:
                # Test first few users as default
                users = User.objects.filter(profile__isnull=False)[:3]
                self.stdout.write(f'Testing first {users.count()} users...')
                
                total_matches = 0
                for user in users:
                    matches = self.test_user_matching(user, ai_service, email_service, dry_run, verbose)
                    total_matches += len(matches)
                
                self.stdout.write(
                    self.style.SUCCESS(f'Total matches found: {total_matches}')
                )

            self.stdout.write(
                self.style.SUCCESS('AI Matching System test completed!')
            )

        except Exception as e:
            logger.error(f"AI matching test failed: {str(e)}")
            self.stdout.write(
                self.style.ERROR(f'AI matching test failed: {str(e)}')
            )

    def test_user_matching(self, user, ai_service, email_service, dry_run, verbose):
        """Test AI matching for a specific user"""
        self.stdout.write(f'Testing user: {user.username}')
        
        if verbose:
            self.stdout.write(f'   Email: {user.email}')
            self.stdout.write(f'   Location: {user.profile.location}')
            self.stdout.write(f'   Interests: {user.profile.interests}')
            self.stdout.write(f'   Role: {user.profile.role}')

        try:
            # Run AI matching
            matches_data = ai_service.find_matches_for_user(user)
            
            if matches_data:
                self.stdout.write(f'   AI found {len(matches_data)} high-quality matches')
                
                if verbose:
                    for i, match_data in enumerate(matches_data[:3], 1):  # Show first 3
                        match = match_data['match']
                        ai_data = match_data['ai_data']
                        self.stdout.write(f'      {i}. {match.grant.title}')
                        self.stdout.write(f'         Score: {ai_data.get("match_score", 0)}/100')
                        self.stdout.write(f'         Reasoning: {ai_data.get("reasoning", "N/A")}')
                
                # Generate personalized notifications
                notifications = ai_service.generate_personalized_notifications(matches_data)
                
                if verbose:
                    self.stdout.write(f'   Generated {len(notifications)} personalized notifications')
                
                # Test email sending (if not dry run)
                if not dry_run:
                    sent_count = 0
                    for notification_data in notifications[:2]:  # Send first 2
                        match = notification_data['match']
                        recommendation = notification_data['recommendation']
                        
                        success = self.send_test_notification(
                            email_service, user, match, recommendation
                        )
                        if success:
                            sent_count += 1
                    
                    self.stdout.write(f'   Sent {sent_count} test notifications')
                else:
                    self.stdout.write(f'   [DRY RUN] Would send {len(notifications)} notifications')
                
                return matches_data
            else:
                self.stdout.write(f'   No high-quality matches found for {user.username}')
                return []
                
        except Exception as e:
            logger.error(f"Failed to test user {user.username}: {str(e)}")
            self.stdout.write(
                self.style.ERROR(f'   Failed to test {user.username}: {str(e)}')
            )
            return []

    def send_test_notification(self, email_service, user, match, recommendation):
        """Send a test notification"""
        try:
            subject = f'[TEST] {recommendation.get("subject_line", f"Grant Match: {match.grant.title}")}'
            
            context = {
                'user': user,
                'grant': match.grant,
                'match': match,
                'recommendation': recommendation,
                'ai_enhanced': True,
                'test_mode': True,
            }
            
            return email_service._send_email(
                user, 
                subject, 
                'emails/ai_enhanced_grant_match.html', 
                context
            )
            
        except Exception as e:
            logger.error(f"Failed to send test notification: {str(e)}")
            return False