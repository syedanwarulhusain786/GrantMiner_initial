from django.core.management.base import BaseCommand
from django.template.loader import render_to_string
from django.contrib.auth.models import User
from grants.models import Grant, Match
from notifications.models import EmailNotification, NotificationPreferences
from users.models import UserProfile
import uuid


class Command(BaseCommand):
    help = 'Demo the email notification templates'

    def handle(self, *args, **options):
        self.stdout.write(
            self.style.SUCCESS('Demo Email Notification Templates...')
        )
        
        # Create or get test user
        user, created = User.objects.get_or_create(
            username='demouser',
            defaults={
                'email': 'demo@example.com',
                'first_name': 'Demo',
                'last_name': 'User',
            }
        )
        
        # Create user profile
        profile, created = UserProfile.objects.get_or_create(
            user=user,
            defaults={
                'role': 'user',
                'location': 'San Francisco, CA',
                'interests': 'technology, education, healthcare, environment',
                'eligibility': 'Non-profit organization focused on social impact'
            }
        )
        
        # Create sample grant
        grant, created = Grant.objects.get_or_create(
            title='AI Technology Innovation Grant',
            defaults={
                'source': 'FundsforNGOs',
                'link': 'https://example.com/ai-grant',
                'description': 'Funding for innovative AI technology solutions in education and healthcare sectors. Supporting organizations that develop artificial intelligence tools and platforms for social impact.',
                'funding_amount': '$75,000 - $150,000',
                'eligibility': 'Non-profit organizations working in AI technology and education',
                'recipient_type': 'Non-profit organizations'
            }
        )
        
        # Create sample match
        match, created = Match.objects.get_or_create(
            user=user,
            grant=grant,
            defaults={
                'match_score': 0.85
            }
        )
        
        # Demo grant match notification template
        self.stdout.write('Generating Grant Match Notification Email...')
        
        context = {
            'user_name': user.get_full_name() or user.username,
            'grant_title': grant.title,
            'grant_source': grant.source,
            'grant_description': grant.description,
            'funding_amount': grant.funding_amount or 'Not specified',
            'deadline': 'December 31, 2024',
            'recipient_type': grant.recipient_type,
            'eligibility': grant.eligibility,
            'match_score': int(match.match_score * 100),
            'grant_link': grant.link,
            'user_interests': 'technology, education, healthcare',
            'dashboard_link': 'http://127.0.0.1:8000/dashboard/',
            'unsubscribe_link': 'http://127.0.0.1:8000/settings/',
        }
        
        try:
            html_content = render_to_string('emails/grant_match_notification.html', context)
            
            # Save to file for preview
            with open('grant_match_email_demo.html', 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            self.stdout.write(
                self.style.SUCCESS('Grant match notification template generated!')
            )
            self.stdout.write('Saved to: grant_match_email_demo.html')
            
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Error generating template: {str(e)}')
            )
        
        # Demo weekly summary template
        self.stdout.write('Generating Weekly Summary Email...')
        
        # Create additional sample matches
        sample_matches = [
            {'grant': grant, 'match_score': 0.85},
        ]
        
        context = {
            'user_name': user.get_full_name() or user.username,
            'total_grants': 150,
            'total_matches': 3,
            'avg_match_score': 78,
            'top_matches': sample_matches,
            'dashboard_link': 'http://127.0.0.1:8000/dashboard/',
            'unsubscribe_link': 'http://127.0.0.1:8000/settings/',
        }
        
        try:
            html_content = render_to_string('emails/weekly_summary.html', context)
            
            # Save to file for preview
            with open('weekly_summary_email_demo.html', 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            self.stdout.write(
                self.style.SUCCESS('Weekly summary template generated!')
            )
            self.stdout.write('Saved to: weekly_summary_email_demo.html')
            
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Error generating template: {str(e)}')
            )
        
        self.stdout.write(
            self.style.SUCCESS('Email template demo completed!')
        )
        self.stdout.write('Open the generated HTML files in your browser to preview the emails.')
