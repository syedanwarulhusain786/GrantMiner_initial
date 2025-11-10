from django.contrib import admin
from .models import Grant, Match


@admin.register(Grant)
class GrantAdmin(admin.ModelAdmin):
    list_display = ['title', 'source', 'funding_amount', 'deadline', 'created_at']
    list_filter = ['source', 'created_at', 'deadline']
    search_fields = ['title', 'description', 'eligibility']
    readonly_fields = ['id', 'created_at', 'updated_at']
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'source', 'link', 'description')
        }),
        ('Grant Details', {
            'fields': ('funding_amount', 'eligibility', 'recipient_type', 'deadline')
        }),
        ('Metadata', {
            'fields': ('id', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ['user', 'grant', 'match_score', 'created_at']
    list_filter = ['match_score', 'created_at', 'grant__source']
    search_fields = ['user__username', 'grant__title']
    readonly_fields = ['id', 'created_at']
    
    fieldsets = (
        ('Match Information', {
            'fields': ('user', 'grant', 'match_score')
        }),
        ('Metadata', {
            'fields': ('id', 'created_at'),
            'classes': ('collapse',)
        }),
    )
