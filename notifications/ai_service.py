"""
Fallback AI matching service that works without OpenAI API
"""
import json
import logging
from django.conf import settings
from django.utils import timezone
from grants.models import Grant, Match
from users.models import UserProfile
from .models import EmailNotification, NotificationPreferences

logger = logging.getLogger(__name__)


class AIMatchingService:
    def __init__(self):
        """Initialize with fallback mode"""
        self.ai_enabled = bool(getattr(settings, 'OPENAI_API_KEY', ''))
        if not self.ai_enabled:
            logger.warning("OpenAI API key not found. Using fallback matching algorithm.")
    
    def analyze_user_profile(self, user_profile):
        """
        Analyze user profile and extract key matching criteria (fallback version)
        """
        try:
            # Simple keyword extraction
            interests = user_profile.interests.split(',') if user_profile.interests else []
            interests = [interest.strip().lower() for interest in interests if interest.strip()]
            
            analysis = {
                'primary_interests': interests[:3],
                'secondary_interests': interests[3:],
                'location_preferences': [user_profile.location] if user_profile.location else [],
                'organization_type': user_profile.role,
                'funding_needs': ['general funding'],
                'keywords': interests
            }
            
            logger.info(f"Fallback analysis completed for user {user_profile.user.username}")
            return analysis
            
        except Exception as e:
            logger.error(f"Analysis failed for user {user_profile.user.username}: {str(e)}")
            return self._fallback_analysis(user_profile)
    
    def calculate_match_score(self, user_analysis, grant):
        """
        Calculate match score using keyword matching (fallback version)
        """
        try:
            score = 0
            keywords = user_analysis.get('keywords', [])
            
            # Create grant text for matching
            grant_text = f"{grant.title} {grant.description} {grant.eligibility}".lower()
            
            # Calculate keyword matches
            matches = 0
            for keyword in keywords:
                if keyword.lower() in grant_text:
                    matches += 1
            
            # Calculate score based on matches
            if matches > 0:
                score = min(90, matches * 25)  # Cap at 90 for fallback
            
            # Add bonus for organization type match
            if user_analysis.get('organization_type', '').lower() in grant.recipient_type.lower():
                score += 10
            
            # Add bonus for location relevance
            if user_analysis.get('location_preferences', []):
                location = user_analysis['location_preferences'][0].lower()
                if any(loc in grant_text for loc in location.split(',')):
                    score += 5
            
            score = min(score, 100)  # Cap at 100
            
            return {
                'match_score': score,
                'reasoning': f'Keyword matching found {matches} matches with fallback algorithm',
                'strengths': ['Keyword alignment'] if matches > 0 else [],
                'concerns': ['Using fallback matching - limited analysis']
            }
            
        except Exception as e:
            logger.error(f"Match calculation failed for grant '{grant.title}': {str(e)}")
            return self._fallback_match_score(user_analysis, grant)
    
    def generate_match_recommendation(self, user, grant, match_score_data):
        """
        Generate recommendation using template-based approach (fallback version)
        """
        try:
            score = match_score_data.get('match_score', 0)
            
            # Generate recommendation based on score
            if score >= 80:
                recommendation_text = f"This is an excellent match for {user.first_name or user.username}! The grant aligns perfectly with your interests and organizational focus."
                urgency = 'high'
                call_to_action = 'Apply Immediately'
            elif score >= 60:
                recommendation_text = f"This grant shows strong potential for {user.first_name or user.username}. It matches several of your key interests and could be a great opportunity."
                urgency = 'medium'
                call_to_action = 'Review and Apply'
            else:
                recommendation_text = f"This grant has some alignment with your profile. Consider reviewing the details to see if it fits your current needs."
                urgency = 'low'
                call_to_action = 'Learn More'
            
            recommendation = {
                'subject_line': f'Grant Match ({score}%): {grant.title}',
                'recommendation': recommendation_text,
                'action_items': [
                    'Review grant details carefully',
                    'Check eligibility requirements',
                    'Prepare application materials',
                    'Submit before deadline'
                ],
                'urgency': urgency,
                'call_to_action': call_to_action,
                'strengths': match_score_data.get('strengths', []),
                'concerns': match_score_data.get('concerns', [])
            }
            
            logger.info(f"Fallback recommendation generated for user {user.username} and grant '{grant.title}'")
            return recommendation
            
        except Exception as e:
            logger.error(f"Recommendation generation failed: {str(e)}")
            return self._fallback_recommendation(user, grant, match_score_data)
    
    def _fallback_analysis(self, user_profile):
        """Fallback analysis when everything fails"""
        interests = user_profile.interests.split(',') if user_profile.interests else []
        return {
            'primary_interests': interests[:3],
            'secondary_interests': interests[3:],
            'location_preferences': [user_profile.location] if user_profile.location else [],
            'organization_type': user_profile.role,
            'funding_needs': ['general funding'],
            'keywords': interests
        }
    
    def _fallback_match_score(self, user_analysis, grant):
        """Fallback match scoring when everything fails"""
        return {
            'match_score': 50,  # Default moderate score
            'reasoning': 'Fallback matching - limited analysis available',
            'strengths': ['Basic compatibility'],
            'concerns': ['Limited analysis available']
        }
    
    def _fallback_recommendation(self, user, grant, match_score_data):
        """Fallback recommendation when everything fails"""
        return {
            'subject_line': f'Grant Opportunity: {grant.title}',
            'recommendation': f'We found a grant opportunity that may be of interest to {user.first_name or user.username}.',
            'action_items': [
                'Review grant details',
                'Check eligibility',
                'Consider applying'
            ],
            'urgency': 'medium',
            'call_to_action': 'View Details',
            'strengths': ['Potential match'],
            'concerns': ['Limited analysis']
        }


class AdvancedMatchingService:
    def __init__(self):
        self.ai_service = AIMatchingService()
    
    def find_matches_for_user(self, user):
        """
        Advanced matching for a user (with fallback support)
        """
        if not hasattr(user, 'profile') or not user.profile:
            logger.warning(f"User {user.username} has no profile")
            return []
        
        try:
            # Analyze user profile
            user_analysis = self.ai_service.analyze_user_profile(user.profile)
            
            # Get unmatched grants
            unmatched_grants = Grant.objects.exclude(matches__user=user)
            
            matches_created = []
            for grant in unmatched_grants:
                # Calculate match score
                match_data = self.ai_service.calculate_match_score(user_analysis, grant)
                match_score = match_data.get('match_score', 0) / 100.0  # Convert to 0-1 scale
                
                # Only create matches above threshold
                if match_score >= 0.6:  # 60% threshold
                    match, created = Match.objects.get_or_create(
                        user=user,
                        grant=grant,
                        defaults={
                            'match_score': match_score,
                            'created_at': timezone.now()
                        }
                    )
                    
                    if created:
                        logger.info(f"Created match: {match_score:.2f} for {user.username} and '{grant.title}'")
                        matches_created.append({
                            'match': match,
                            'ai_data': match_data,
                            'user_analysis': user_analysis
                        })
            
            return matches_created
            
        except Exception as e:
            logger.error(f"Matching failed for user {user.username}: {str(e)}")
            return []
    
    def generate_personalized_notifications(self, matches_data):
        """
        Generate personalized notifications for matches
        """
        notifications = []
        
        for match_data in matches_data:
            match = match_data['match']
            ai_data = match_data['ai_data']
            
            try:
                # Generate recommendation
                recommendation = self.ai_service.generate_match_recommendation(
                    match.user, 
                    match.grant, 
                    ai_data
                )
                
                notifications.append({
                    'match': match,
                    'recommendation': recommendation,
                    'ai_data': ai_data
                })
                
            except Exception as e:
                logger.error(f"Failed to generate recommendation for match {match.id}: {str(e)}")
        
        return notifications