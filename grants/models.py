from django.db import models
from django.contrib.auth.models import User
import uuid


class Grant(models.Model):
    SOURCE_CHOICES = [
        ('FundsforNGOs', 'FundsforNGOs'),
        ('HelloAlice', 'HelloAlice'),
        ('SBA.gov', 'SBA.gov'),
        ('Grants.gov', 'Grants.gov'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=500)
    source = models.CharField(max_length=50, choices=SOURCE_CHOICES)
    link = models.URLField()
    description = models.TextField()
    deadline = models.DateField(blank=True, null=True)
    funding_amount = models.CharField(max_length=100, blank=True, null=True)
    eligibility = models.CharField(max_length=1000)
    recipient_type = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.title} - {self.source}"
    
    class Meta:
        verbose_name = "Grant"
        verbose_name_plural = "Grants"
        ordering = ['-created_at']


class Match(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='matches')
    grant = models.ForeignKey(Grant, on_delete=models.CASCADE, related_name='matches')
    match_score = models.FloatField(help_text="Match score between 0 and 1")
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.grant.title} ({self.match_score:.2f})"
    
    class Meta:
        verbose_name = "Match"
        verbose_name_plural = "Matches"
        ordering = ['-match_score', '-created_at']
        unique_together = ['user', 'grant']
