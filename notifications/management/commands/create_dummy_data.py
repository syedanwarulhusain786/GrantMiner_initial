"""
Create comprehensive dummy data for testing AI matching system
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from grants.models import Grant, Match
from users.models import UserProfile
from notifications.models import NotificationPreferences
import uuid
import datetime
import random

class Command(BaseCommand):
    help = 'Create comprehensive dummy data for AI matching system testing'

    def add_arguments(self, parser):
        parser.add_argument(
            '--users',
            type=int,
            default=5,
            help='Number of test users to create (default: 5)',
        )
        parser.add_argument(
            '--grants',
            type=int,
            default=20,
            help='Number of test grants to create (default: 20)',
        )

    def handle(self, *args, **options):
        self.stdout.write(
            self.style.SUCCESS('Creating dummy data for AI matching...')
        )

        users_count = options['users']
        grants_count = options['grants']

        # Create test users
        users = self.create_test_users(users_count)
        
        # Create test grants
        grants = self.create_test_grants(grants_count)
        
        # Create some existing matches
        self.create_test_matches(users, grants)

        self.stdout.write(
            self.style.SUCCESS(f'Created {len(users)} users, {len(grants)} grants!')
        )

    def create_test_users(self, count):
        """Create diverse test users with different profiles"""
        users = []
        
        # User profiles with different interests and characteristics
        user_profiles = [
            {
                'username': 'test_education_leader',
                'email': 'education@test.com',
                'first_name': 'Sarah',
                'last_name': 'Johnson',
                'profile': {
                    'role': 'admin',
                    'location': 'San Francisco, CA',
                    'interests': 'education, technology, STEM, youth development, digital literacy',
                    'eligibility': 'Non-profit educational organization serving underserved communities'
                }
            },
            {
                'username': 'test_healthcare_nurse',
                'email': 'healthcare@test.com',
                'first_name': 'Michael',
                'last_name': 'Chen',
                'profile': {
                    'role': 'user',
                    'location': 'New York, NY',
                    'interests': 'healthcare, mental health, community health, nursing, public health',
                    'eligibility': 'Healthcare professional working in community health centers'
                }
            },
            {
                'username': 'test_environmental_activist',
                'email': 'environment@test.com',
                'first_name': 'Emma',
                'last_name': 'Rodriguez',
                'profile': {
                    'role': 'user',
                    'location': 'Portland, OR',
                    'interests': 'environment, sustainability, climate change, renewable energy, conservation',
                    'eligibility': 'Environmental non-profit focused on climate action and sustainability'
                }
            },
            {
                'username': 'test_tech_startup',
                'email': 'startup@test.com',
                'first_name': 'David',
                'last_name': 'Kim',
                'profile': {
                    'role': 'user',
                    'location': 'Austin, TX',
                    'interests': 'technology, innovation, entrepreneurship, AI, software development',
                    'eligibility': 'Early-stage technology startup developing AI solutions'
                }
            },
            {
                'username': 'test_arts_culture',
                'email': 'arts@test.com',
                'first_name': 'Maria',
                'last_name': 'Garcia',
                'profile': {
                    'role': 'user',
                    'location': 'Los Angeles, CA',
                    'interests': 'arts, culture, music, community arts, creative expression',
                    'eligibility': 'Arts organization promoting cultural diversity and community engagement'
                }
            }
        ]

        for i, user_data in enumerate(user_profiles[:count]):
            try:
                # Create user
                user, created = User.objects.get_or_create(
                    username=user_data['username'],
                    defaults={
                        'email': user_data['email'],
                        'first_name': user_data['first_name'],
                        'last_name': user_data['last_name'],
                    }
                )
                
                if created:
                    user.set_password('testpassword123')
                    user.save()

                # Create user profile
                profile, created = UserProfile.objects.get_or_create(
                    user=user,
                    defaults=user_data['profile']
                )

                # Create notification preferences
                NotificationPreferences.objects.get_or_create(
                    user=user,
                    defaults={
                        'email_notifications': True,
                        'new_match_notifications': True,
                        'deadline_reminders': True,
                        'weekly_summaries': True,
                        'notification_frequency': 'immediate'
                    }
                )

                users.append(user)
                self.stdout.write(f'Created user: {user.username}')

            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'Failed to create user {user_data["username"]}: {str(e)}')
                )

        return users

    def create_test_grants(self, count):
        """Create diverse test grants covering different sectors"""
        grants = []
        
        # Grant templates with different focus areas
        grant_templates = [
            {
                'title': 'TEST_Education Innovation Grant',
                'source': 'FundsforNGOs',
                'description': 'Funding for innovative educational programs that use technology to improve learning outcomes in underserved communities.',
                'eligibility': 'Non-profit educational organizations, schools, and educational technology initiatives',
                'recipient_type': 'Education, Non-profit',
                'funding_amount': '$25,000 - $100,000',
            },
            {
                'title': 'TEST_Healthcare Access Initiative',
                'source': 'Grants.gov',
                'description': 'Support for healthcare programs that improve access to quality healthcare services in rural and underserved areas.',
                'eligibility': 'Healthcare organizations, community health centers, hospitals, and health advocacy groups',
                'recipient_type': 'Healthcare, Non-profit',
                'funding_amount': '$50,000 - $200,000',
            },
            {
                'title': 'TEST_Environmental Sustainability Fund',
                'source': 'SBA.gov',
                'description': 'Grants for environmental projects focused on climate change mitigation, renewable energy adoption, and sustainable community development.',
                'eligibility': 'Environmental organizations, green technology companies, and sustainability-focused initiatives',
                'recipient_type': 'Environment, Technology',
                'funding_amount': '$30,000 - $150,000',
            },
            {
                'title': 'TEST_Technology Innovation Award',
                'source': 'HelloAlice',
                'description': 'Funding for technology startups and innovation projects that address social challenges.',
                'eligibility': 'Technology startups, software companies, and innovation-focused organizations',
                'recipient_type': 'Technology, Startup',
                'funding_amount': '$15,000 - $75,000',
            },
            {
                'title': 'TEST_Arts and Culture Grant',
                'source': 'FundsforNGOs',
                'description': 'Support for arts and cultural programs that promote community engagement, cultural diversity, and creative expression.',
                'eligibility': 'Arts organizations, cultural centers, and community arts programs',
                'recipient_type': 'Arts, Culture',
                'funding_amount': '$10,000 - $50,000',
            }
        ]

        for i in range(count):
            try:
                # Select a random template
                template = random.choice(grant_templates)
                
                # Add variation to the title
                variation = random.choice(['', ' - Phase II', ' - Expansion', ' - Innovation'])
                title = template['title'] + variation
                
                # Create grant with some randomization
                grant = Grant.objects.create(
                    id=uuid.uuid4(),
                    title=title,
                    source=template['source'],
                    link=f'http://example.com/grant/{i+1}',
                    description=template['description'],
                    deadline=datetime.date.today() + datetime.timedelta(days=random.randint(30, 180)),
                    funding_amount=template['funding_amount'],
                    eligibility=template['eligibility'],
                    recipient_type=template['recipient_type'],
                    created_at=timezone.now() - datetime.timedelta(days=random.randint(1, 30)),
                    updated_at=timezone.now()
                )
                
                grants.append(grant)
                self.stdout.write(f'Created grant: {grant.title}')

            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'Failed to create grant {i+1}: {str(e)}')
                )

        return grants

    def create_test_matches(self, users, grants):
        """Create some existing matches for testing"""
        self.stdout.write('Creating test matches...')
        
        matches_created = 0
        
        # Create matches for a subset of users and grants
        for user in users[:3]:  # Only first 3 users
            for grant in grants[:5]:  # Only first 5 grants
                if random.random() < 0.3:  # 30% chance of existing match
                    try:
                        match_score = random.uniform(0.6, 0.95)
                        Match.objects.get_or_create(
                            user=user,
                            grant=grant,
                            defaults={
                                'match_score': match_score,
                                'created_at': timezone.now() - datetime.timedelta(days=random.randint(1, 7))
                            }
                        )
                        matches_created += 1
                    except Exception as e:
                        self.stdout.write(
                            self.style.ERROR(f'Failed to create match: {str(e)}')
                        )
        
        self.stdout.write(f'Created {matches_created} test matches!')