from django.contrib import admin
from .models import EmailNotification, NotificationPreferences


@admin.register(EmailNotification)
class EmailNotificationAdmin(admin.ModelAdmin):
    list_display = ['user', 'grant', 'notification_type', 'status', 'created_at', 'sent_at']
    list_filter = ['status', 'notification_type', 'created_at']
    search_fields = ['user__username', 'user__email', 'grant__title']
    readonly_fields = ['id', 'created_at']
    ordering = ['-created_at']


@admin.register(NotificationPreferences)
class NotificationPreferencesAdmin(admin.ModelAdmin):
    list_display = ['user', 'email_notifications', 'new_match_notifications', 'notification_frequency']
    list_filter = ['email_notifications', 'new_match_notifications', 'notification_frequency']
    search_fields = ['user__username', 'user__email']
    readonly_fields = ['created_at', 'updated_at']
