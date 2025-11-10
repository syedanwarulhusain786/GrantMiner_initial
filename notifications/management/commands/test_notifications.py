from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from grants.models import Grant, Match
from notifications.services import EmailNotificationService, GrantMatchingService
from notifications.models import NotificationPreferences
import uuid


class Command(BaseCommand):
    help = 'Test the email notification system with sample data'

    def handle(self, *args, **options):
        self.stdout.write(
            self.style.SUCCESS('Testing Email Notification System...')
        )
        
        # Create test user if doesn't exist
        user, created = User.objects.get_or_create(
            username='testuser',
            defaults={
                'email': 'test@example.com',
                'first_name': 'Test',
                'last_name': 'User',
            }
        )
        
        if created:
            self.stdout.write('Created test user')
        else:
            self.stdout.write('Test user already exists')
        
        # Create user profile
        from users.models import UserProfile
        profile, created = UserProfile.objects.get_or_create(
            user=user,
            defaults={
                'role': 'user',
                'location': 'New York, NY',
                'interests': 'education, technology, healthcare, environment',
                'eligibility': 'Non-profit organization focused on social impact'
            }
        )
        
        if created:
            self.stdout.write('Created user profile')
        else:
            self.stdout.write('User profile already exists')
        
        # Create notification preferences
        prefs, created = NotificationPreferences.objects.get_or_create(
            user=user,
            defaults={
                'email_notifications': True,
                'new_match_notifications': True,
                'deadline_reminders': True,
                'weekly_summaries': True,
                'notification_frequency': 'immediate'
            }
        )
        
        if created:
            self.stdout.write('Created notification preferences')
        else:
            self.stdout.write('Notification preferences already exist')
        
        # Create sample grants
        sample_grants = [
            {
                'title': 'Technology Innovation Grant for Education',
                'source': 'FundsforNGOs',
                'link': 'https://example.com/grant1',
                'description': 'Funding for innovative technology solutions in education sector. Supporting organizations that develop educational technology tools and platforms.',
                'funding_amount': '$50,000 - $100,000',
                'eligibility': 'Non-profit organizations working in education technology',
                'recipient_type': 'Non-profit organizations'
            },
            {
                'title': 'Healthcare Access Initiative',
                'source': 'Grants.gov',
                'link': 'https://example.com/grant2',
                'description': 'Supporting healthcare access programs for underserved communities. Focus on technology solutions for healthcare delivery.',
                'funding_amount': '$25,000 - $75,000',
                'eligibility': 'Healthcare organizations and technology companies',
                'recipient_type': 'Healthcare organizations'
            },
            {
                'title': 'Environmental Technology Solutions',
                'source': 'HelloAlice',
                'link': 'https://example.com/grant3',
                'description': 'Funding for environmental technology and sustainability solutions. Supporting green technology innovation.',
                'funding_amount': '$30,000 - $80,000',
                'eligibility': 'Environmental organizations and tech companies',
                'recipient_type': 'Environmental organizations'
            }
        ]
        
        created_grants = []
        for grant_data in sample_grants:
            grant, created = Grant.objects.get_or_create(
                title=grant_data['title'],
                defaults=grant_data
            )
            if created:
                created_grants.append(grant)
                self.stdout.write(f'Created grant: {grant.title}')
            else:
                self.stdout.write(f'Grant already exists: {grant.title}')
        
        # Initialize services
        email_service = EmailNotificationService()
        matching_service = GrantMatchingService()
        
        # Find matches for the user
        self.stdout.write('Finding matches for test user...')
        matches = matching_service.find_matches_for_user(user)
        
        if matches:
            self.stdout.write(f'Found {len(matches)} matches')
            
            # Send email notifications
            self.stdout.write('Sending email notifications...')
            sent_count = 0
            
            for match in matches:
                if email_service.send_grant_match_notification(user, match.grant, match):
                    sent_count += 1
                    self.stdout.write(f'Sent notification for: {match.grant.title}')
                else:
                    self.stdout.write(f'Failed to send notification for: {match.grant.title}')
            
            self.stdout.write(
                self.style.SUCCESS(f'Successfully sent {sent_count} email notifications!')
            )
            
        else:
            self.stdout.write('No matches found for test user')
        
        # Test weekly summary
        self.stdout.write('Testing weekly summary...')
        if email_service.send_weekly_summary(user):
            self.stdout.write('Weekly summary sent successfully!')
        else:
            self.stdout.write('Failed to send weekly summary')
        
        self.stdout.write(
            self.style.SUCCESS('Email notification system test completed!')
        )
        self.stdout.write(
            self.style.WARNING('Check the email logs and your email inbox for notifications')
        )
