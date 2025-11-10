from django.db import models
from django.contrib.auth.models import User
from grants.models import Grant, Match
import uuid


class EmailNotification(models.Model):
    NOTIFICATION_TYPES = [
        ('new_match', 'New Grant Match'),
        ('deadline_reminder', 'Deadline Reminder'),
        ('weekly_summary', 'Weekly Summary'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('sent', 'Sent'),
        ('failed', 'Failed'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='email_notifications')
    grant = models.ForeignKey(Grant, on_delete=models.CASCADE, related_name='email_notifications')
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name='email_notifications', null=True, blank=True)
    notification_type = models.CharField(max_length=20, choices=NOTIFICATION_TYPES, default='new_match')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    subject = models.CharField(max_length=200)
    sent_at = models.DateTimeField(null=True, blank=True)
    error_message = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.grant.title} ({self.status})"
    
    class Meta:
        verbose_name = "Email Notification"
        verbose_name_plural = "Email Notifications"
        ordering = ['-created_at']


class NotificationPreferences(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='notification_preferences')
    email_notifications = models.BooleanField(default=True)
    new_match_notifications = models.BooleanField(default=True)
    deadline_reminders = models.BooleanField(default=True)
    weekly_summaries = models.BooleanField(default=False)
    notification_frequency = models.CharField(
        max_length=10,
        choices=[
            ('immediate', 'Immediate'),
            ('daily', 'Daily'),
            ('weekly', 'Weekly'),
        ],
        default='immediate'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username} - Notification Preferences"
    
    class Meta:
        verbose_name = "Notification Preferences"
        verbose_name_plural = "Notification Preferences"
