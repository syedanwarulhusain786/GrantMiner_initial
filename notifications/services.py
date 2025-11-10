from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
from django.contrib.auth.models import User
from django.utils import timezone
from django.db import models
from grants.models import Grant, Match
from .models import EmailNotification, NotificationPreferences
import logging

logger = logging.getLogger(__name__)


class EmailNotificationService:
    """Service for sending email notifications to users"""
    
    def __init__(self):
        self.from_email = getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@grantmatcher.com')
    
    def send_grant_match_notification(self, user, grant, match):
        """Send notification for a new grant match"""
        try:
            # Check if user has notifications enabled
            prefs = self._get_notification_preferences(user)
            if not prefs.email_notifications or not prefs.new_match_notifications:
                return False
            
            # Check if notification already sent
            if EmailNotification.objects.filter(
                user=user, 
                grant=grant, 
                notification_type='new_match'
            ).exists():
                return False
            
            # Prepare email context
            context = {
                'user_name': user.get_full_name() or user.username,
                'grant_title': grant.title,
                'grant_source': grant.source,
                'grant_description': grant.description,
                'funding_amount': grant.funding_amount or 'Not specified',
                'deadline': grant.deadline.strftime('%B %d, %Y') if grant.deadline else 'No deadline',
                'recipient_type': grant.recipient_type,
                'eligibility': grant.eligibility,
                'match_score': int(match.match_score * 100),
                'grant_link': grant.link,
                'user_interests': self._get_user_interests(user),
                'dashboard_link': f"{settings.BASE_URL}/dashboard/",
                'unsubscribe_link': f"{settings.BASE_URL}/settings/",
            }
            
            # Render HTML template
            html_content = render_to_string('emails/grant_match_notification.html', context)
            
            # Create email
            subject = f"🎯 New Grant Match: {grant.title[:50]}..."
            email = EmailMultiAlternatives(
                subject=subject,
                body=f"New grant match found: {grant.title}",
                from_email=self.from_email,
                to=[user.email]
            )
            email.attach_alternative(html_content, "text/html")
            
            # Send email
            email.send()
            
            # Create notification record
            EmailNotification.objects.create(
                user=user,
                grant=grant,
                match=match,
                notification_type='new_match',
                status='sent',
                subject=subject,
                sent_at=timezone.now()
            )
            
            logger.info(f"Grant match notification sent to {user.email} for grant {grant.id}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to send grant match notification: {str(e)}")
            
            # Create failed notification record
            EmailNotification.objects.create(
                user=user,
                grant=grant,
                match=match,
                notification_type='new_match',
                status='failed',
                subject=subject,
                error_message=str(e)
            )
            return False
    
    def send_weekly_summary(self, user):
        """Send weekly summary of grants and matches"""
        try:
            # Check if user has weekly summaries enabled
            prefs = self._get_notification_preferences(user)
            if not prefs.email_notifications or not prefs.weekly_summaries:
                return False
            
            # Get user's recent matches
            recent_matches = Match.objects.filter(user=user).order_by('-created_at')[:5]
            if not recent_matches.exists():
                return False
            
            # Calculate stats
            total_grants = Grant.objects.count()
            total_matches = Match.objects.filter(user=user).count()
            avg_match_score = Match.objects.filter(user=user).aggregate(
                avg_score=models.Avg('match_score')
            )['avg_score'] or 0
            
            # Prepare email context
            context = {
                'user_name': user.get_full_name() or user.username,
                'total_grants': total_grants,
                'total_matches': total_matches,
                'avg_match_score': int(avg_match_score * 100),
                'top_matches': recent_matches,
                'dashboard_link': f"{settings.BASE_URL}/dashboard/",
                'unsubscribe_link': f"{settings.BASE_URL}/settings/",
            }
            
            # Render HTML template
            html_content = render_to_string('emails/weekly_summary.html', context)
            
            # Create email
            subject = f"📊 Weekly Grant Summary - {total_matches} New Matches"
            email = EmailMultiAlternatives(
                subject=subject,
                body=f"Weekly summary: {total_matches} new grant matches",
                from_email=self.from_email,
                to=[user.email]
            )
            email.attach_alternative(html_content, "text/html")
            
            # Send email
            email.send()
            
            logger.info(f"Weekly summary sent to {user.email}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to send weekly summary: {str(e)}")
            return False
    
    def _get_notification_preferences(self, user):
        """Get or create notification preferences for user"""
        prefs, created = NotificationPreferences.objects.get_or_create(
            user=user,
            defaults={
                'email_notifications': True,
                'new_match_notifications': True,
                'deadline_reminders': True,
                'weekly_summaries': False,
                'notification_frequency': 'immediate'
            }
        )
        return prefs
    
    def _get_user_interests(self, user):
        """Get user's interests as a formatted string"""
        try:
            profile = user.profile
            if profile and profile.interests:
                interests = profile.interests.split(',')
                return ', '.join([interest.strip() for interest in interests[:3]])
        except:
            pass
        return 'General'


class GrantMatchingService:
    """Service for matching grants with user interests"""
    
    def find_matches_for_user(self, user):
        """Find grants that match user's interests"""
        try:
            profile = user.profile
            if not profile or not profile.interests:
                return []
            
            user_interests = [interest.strip().lower() for interest in profile.interests.split(',')]
            matches = []
            
            # Get all grants
            grants = Grant.objects.all()
            
            for grant in grants:
                # Skip if already matched
                if Match.objects.filter(user=user, grant=grant).exists():
                    continue
                
                # Calculate match score
                match_score = self._calculate_match_score(user_interests, grant)
                
                # Only create matches with score > 0.3 (30%)
                if match_score > 0.3:
                    match = Match.objects.create(
                        user=user,
                        grant=grant,
                        match_score=match_score
                    )
                    matches.append(match)
            
            return matches
            
        except Exception as e:
            logger.error(f"Failed to find matches for user {user.username}: {str(e)}")
            return []
    
    def _calculate_match_score(self, user_interests, grant):
        """Calculate match score between user interests and grant"""
        score = 0.0
        
        # Check title match
        title_words = grant.title.lower().split()
        for interest in user_interests:
            if interest in title_words:
                score += 0.3
        
        # Check description match
        description_words = grant.description.lower().split()
        for interest in user_interests:
            if interest in description_words:
                score += 0.2
        
        # Check eligibility match
        eligibility_words = grant.eligibility.lower().split()
        for interest in user_interests:
            if interest in eligibility_words:
                score += 0.2
        
        # Check recipient type match
        recipient_words = grant.recipient_type.lower().split()
        for interest in user_interests:
            if interest in recipient_words:
                score += 0.1
        
        # Normalize score to 0-1 range
        return min(score, 1.0)
