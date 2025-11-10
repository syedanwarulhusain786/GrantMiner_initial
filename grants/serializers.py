from rest_framework import serializers
from .models import Grant, Match
from django.contrib.auth.models import User


class GrantSerializer(serializers.ModelSerializer):
    """Serializer for Grant model"""
    class Meta:
        model = Grant
        fields = [
            'id', 'title', 'source', 'link', 'description', 
            'deadline', 'funding_amount', 'eligibility', 
            'recipient_type', 'created_at', 'updated_at'
        ]


class MatchSerializer(serializers.ModelSerializer):
    """Serializer for Match model"""
    grant = GrantSerializer(read_only=True)
    grant_id = serializers.UUIDField(write_only=True)
    
    class Meta:
        model = Match
        fields = [
            'id', 'user', 'grant', 'grant_id', 'match_score', 'created_at'
        ]
        read_only_fields = ['user', 'created_at']


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User model"""
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'email']

