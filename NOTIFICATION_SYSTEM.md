# AI-Enhanced Email Notification System Documentation

## Overview

The Grant Matcher application includes a comprehensive **AI-powered email notification system** that automatically sends beautiful HTML emails to users when new grants match their interests. The system features ChatGPT integration for intelligent analysis and provides robust fallback mechanisms. The system includes:

- **AI-Powered Matching**: ChatGPT integration for intelligent grant analysis
- **Automatic Grant Matching**: Advanced matching based on user interests and AI insights
- **Beautiful HTML Emails**: Modern, responsive email templates with AI-enhanced content
- **Cron Job Integration**: Automated scraping, AI matching, and notification sending
- **User Preferences**: Configurable notification settings with AI personalization
- **Fallback Algorithms**: Robust keyword matching when AI is unavailable
- **Smart Scoring**: 0-100% match scores with detailed AI reasoning
- **Multiple Email Types**: Grant matches and weekly summaries

## System Architecture

### AI Matching Service (`notifications/ai_service.py`)
- **AIMatchingService**: Core AI integration with ChatGPT API
- **AdvancedMatchingService**: High-level matching orchestration
- **Fallback Algorithms**: Robust keyword matching when AI unavailable
- **Smart Analysis**: User profile analysis and grant evaluation
- **Personalized Recommendations**: AI-generated action items and urgency levels

### Models

#### EmailNotification
Tracks all email notifications sent to users:
- `user`: ForeignKey to User
- `grant`: ForeignKey to Grant
- `match`: ForeignKey to Match (optional)
- `notification_type`: Type of notification (new_match, deadline_reminder, weekly_summary)
- `status`: Delivery status (pending, sent, failed)
- `subject`: Email subject line
- `sent_at`: Timestamp when email was sent
- `error_message`: Error details if sending failed

#### NotificationPreferences
User preferences for email notifications:
- `email_notifications`: Master switch for all email notifications
- `new_match_notifications`: Notifications for new grant matches
- `deadline_reminders`: Reminders for upcoming deadlines
- `weekly_summaries`: Weekly summary emails
- `notification_frequency`: How often to send notifications (immediate, daily, weekly)

### Services

#### EmailNotificationService
Handles sending email notifications:
- `send_grant_match_notification()`: Sends notification for new grant match
- `send_weekly_summary()`: Sends weekly summary email
- `_get_notification_preferences()`: Gets user notification preferences
- `_get_user_interests()`: Formats user interests for email

#### GrantMatchingService
Handles grant matching algorithm:
- `find_matches_for_user()`: Finds grants matching user interests
- `_calculate_match_score()`: Calculates match score between user and grant

## Email Templates

### Grant Match Notification
**File**: `templates/emails/grant_match_notification.html`

**Features**:
- Calming blue gradient header
- Match score badge
- Grant details in organized cards
- Call-to-action button
- Responsive design
- Unsubscribe link

**Context Variables**:
- `user_name`: User's full name
- `grant_title`: Grant title
- `grant_source`: Source website
- `grant_description`: Grant description
- `funding_amount`: Funding amount range
- `deadline`: Application deadline
- `recipient_type`: Eligible organization type
- `eligibility`: Eligibility requirements
- `match_score`: Match percentage (0-100)
- `grant_link`: Direct link to grant application
- `user_interests`: User's interests that matched
- `dashboard_link`: Link to user dashboard
- `unsubscribe_link`: Link to unsubscribe

### Weekly Summary
**File**: `templates/emails/weekly_summary.html`

**Features**:
- Lavender gradient header
- Statistics cards (total grants, matches, avg score)
- Top matches grid
- Responsive design
- Dashboard link

**Context Variables**:
- `user_name`: User's full name
- `total_grants`: Total grants in database
- `total_matches`: User's total matches
- `avg_match_score`: Average match score
- `top_matches`: List of top matches
- `dashboard_link`: Link to user dashboard
- `unsubscribe_link`: Link to unsubscribe

## Management Commands

### ai_matching_cron
**File**: `notifications/management/commands/ai_matching_cron.py`

**Purpose**: Enhanced AI-powered cron job with full pipeline

**Usage**:
```bash
# Run full AI pipeline (scrape + AI match + notify)
python manage.py ai_matching_cron --dry-run

# Only AI matching (no scraping)
python manage.py ai_matching_cron --match-only --ai-enabled

# Only scraping
python manage.py ai_matching_cron --scrape-only

# Weekly summaries with AI insights
python manage.py ai_matching_cron --weekly-summary
```

**Features**:
- AI-powered grant matching with ChatGPT integration
- Fallback algorithms when AI unavailable
- Comprehensive error handling and logging
- Configurable match thresholds
- Dry run mode for testing

### create_dummy_data
**File**: `notifications/management/commands/create_dummy_data.py`

**Purpose**: Create comprehensive test data for AI matching system

**Usage**:
```bash
# Create 5 users and 20 grants
python manage.py create_dummy_data --users 5 --grants 20

# Create more comprehensive data
python manage.py create_dummy_data --users 10 --grants 50
```

**Features**:
- Diverse user profiles with varied interests
- Comprehensive grants across different sectors
- Realistic test scenarios for AI matching
- Pre-created matches for testing

### test_ai_matching
**File**: `notifications/management/commands/test_ai_matching.py`

**Purpose**: Test AI matching system with detailed analysis

**Usage**:
```bash
# Test with verbose output
python manage.py test_ai_matching --dry-run --verbose

# Test specific user
python manage.py test_ai_matching --user test_environmental_activist --dry-run

# Test all users
python manage.py test_ai_matching --all-users --dry-run
```

**Features**:
- Comprehensive AI matching testing
- Detailed scoring and reasoning analysis
- Performance metrics and success rates
- Dry run mode for safe testing

### setup_cron
**File**: `notifications/management/commands/setup_cron.py`

**Purpose**: Setup and manage cron jobs for production

**Usage**:
```bash
# Setup cron jobs
python manage.py setup_cron --setup

# Show current configuration
python manage.py setup_cron --show

# Test cron job execution
python manage.py setup_cron --test

# Remove cron jobs
python manage.py setup_cron --remove
```

**Features**:
- Automated cron job configuration
- Multiple schedule options
- System integration
- Testing and management tools

### run_notifications
**File**: `notifications/management/commands/run_notifications.py`

**Purpose**: Main cron job command for automated notifications

**Usage**:
```bash
# Run full pipeline (scrape + match + notify)
python manage.py run_notifications

# Only scrape grants
python manage.py run_notifications --scrape-only

# Only run matching and notifications
python manage.py run_notifications --match-only

# Send weekly summaries
python manage.py run_notifications --weekly-summary
```

**Features**:
- Scrapes grants from multiple sources
- Runs matching algorithm for all users
- Sends email notifications for new matches
- Handles errors gracefully
- Detailed logging

### test_notifications
**File**: `notifications/management/commands/test_notifications.py`

**Purpose**: Test the notification system with sample data

**Usage**:
```bash
python manage.py test_notifications
```

**Features**:
- Creates test user and profile
- Creates sample grants
- Tests matching algorithm
- Attempts to send notifications
- Shows success/failure status

### demo_emails
**File**: `notifications/management/commands/demo_emails.py`

**Purpose**: Generate HTML email templates for preview

**Usage**:
```bash
python manage.py demo_emails
```

**Features**:
- Generates sample email templates
- Saves HTML files for browser preview
- No actual emails sent
- Perfect for testing templates

## Cron Job Setup

### Linux/macOS (crontab)
```bash
# Edit crontab
crontab -e

# Add entries for different schedules
# Daily at 9 AM - Full pipeline
0 9 * * * cd /path/to/grant-matcher && python manage.py run_notifications

# Every 6 hours - Matching only
0 */6 * * * cd /path/to/grant-matcher && python manage.py run_notifications --match-only

# Weekly on Monday at 10 AM - Weekly summaries
0 10 * * 1 cd /path/to/grant-matcher && python manage.py run_notifications --weekly-summary
```

### Windows (Task Scheduler)
1. Open Task Scheduler
2. Create Basic Task
3. Set trigger (daily, weekly, etc.)
4. Set action: Start a program
5. Program: `python`
6. Arguments: `manage.py run_notifications`
7. Start in: `C:\path\to\grant-matcher`

## Email Configuration

### Settings
Add to `settings.py`:
```python
# Email Configuration
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
DEFAULT_FROM_EMAIL = 'noreply@grantmatcher.com'

# Base URL for email links
BASE_URL = 'https://yourdomain.com'
```

### Environment Variables
Create `.env` file:
```env
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=noreply@grantmatcher.com
BASE_URL=https://yourdomain.com
```

### Gmail Setup
1. Enable 2-factor authentication
2. Generate app password
3. Use app password in EMAIL_HOST_PASSWORD

## Matching Algorithm

### How It Works
1. **User Interests**: Comma-separated interests from user profile
2. **Grant Analysis**: Analyzes grant title, description, eligibility, recipient type
3. **Score Calculation**:
   - Title match: +0.3 points
   - Description match: +0.2 points
   - Eligibility match: +0.2 points
   - Recipient type match: +0.1 points
4. **Threshold**: Only matches with score > 0.3 (30%) are created
5. **Uniqueness**: Prevents duplicate matches for same user-grant pair

### Example
**User Interests**: "education, technology, healthcare"
**Grant**: "AI Technology Innovation Grant for Education"

**Matching**:
- "technology" in title: +0.3
- "education" in title: +0.3
- "technology" in description: +0.2
- "education" in description: +0.2
- **Total Score**: 1.0 (100% match)

## Admin Interface

### Email Notifications
- View all sent notifications
- Filter by status, type, user
- Search by user email or grant title
- Track delivery success/failure

### Notification Preferences
- View user notification settings
- Enable/disable notification types
- Set notification frequency
- Bulk update preferences

## Testing

### Manual Testing
```bash
# Test notification system
python manage.py test_notifications

# Generate email previews
python manage.py demo_emails

# Test specific functionality
python manage.py run_notifications --match-only
```

### Email Preview
1. Run `python manage.py demo_emails`
2. Open generated HTML files in browser
3. Test responsive design
4. Verify all links work

### Production Testing
1. Set up test email account
2. Configure SMTP settings
3. Run test command
4. Check email delivery
5. Verify HTML rendering

## Troubleshooting

### Common Issues

#### Email Authentication Failed
**Error**: `Authentication Required`
**Solution**: 
- Check EMAIL_HOST_USER and EMAIL_HOST_PASSWORD
- Use app password for Gmail
- Verify 2FA is enabled

#### No Matches Found
**Cause**: User has no interests or no grants in database
**Solution**:
- Add user interests to profile
- Run grant scraping first
- Check matching algorithm thresholds

#### Template Errors
**Error**: `TemplateDoesNotExist`
**Solution**:
- Verify template files exist
- Check template paths in settings
- Run `python manage.py demo_emails` to test

#### Cron Job Not Running
**Cause**: Incorrect path or permissions
**Solution**:
- Use absolute paths in crontab
- Check file permissions
- Test command manually first

### Logging
Check logs in `logs/grant_matcher.log` for:
- Email sending attempts
- Matching algorithm results
- Error messages and stack traces
- Performance metrics

## Future Enhancements

### Planned Features
- **Email Templates**: More notification types (deadline reminders, application status)
- **Advanced Matching**: Machine learning-based matching algorithm
- **Email Analytics**: Open rates, click tracking, engagement metrics
- **Bulk Operations**: Mass email sending for announcements
- **Email Scheduling**: Send emails at optimal times
- **A/B Testing**: Test different email templates
- **Unsubscribe Management**: Better unsubscribe handling
- **Email Validation**: Verify email addresses before sending

### Technical Improvements
- **Queue System**: Use Celery for background email processing
- **Email Service**: Integration with SendGrid, Mailgun, or AWS SES
- **Template Engine**: More advanced template system
- **Email Testing**: Automated email testing framework
- **Performance**: Optimize matching algorithm for large datasets
- **Monitoring**: Real-time email delivery monitoring
- **Caching**: Cache user preferences and grant data
- **Rate Limiting**: Prevent email spam and abuse

## Support

For issues or questions:
1. Check the logs in `logs/grant_matcher.log`
2. Run test commands to isolate issues
3. Verify email configuration settings
4. Test with demo command first
5. Check Django admin for notification records

---

**Grant Matcher Email Notification System** - Automated, beautiful, and intelligent email notifications for grant opportunities. 📧✨
