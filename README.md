# Grant Matcher - Modern Django Web Application

A comprehensive grant-matching web application built with Django, featuring a modern UI with calming color schemes, full-screen responsive design, and intelligent grant matching capabilities. This application helps organizations find and match with relevant funding opportunities from multiple sources.

## 🌟 Features

### 🎨 Modern UI/UX
- **Calming Color Palette**: Serene ocean-themed colors for reduced stress and better focus
- **Full-Screen Responsive Design**: Utilizes entire screen width for optimal content display
- **Glassmorphism Effects**: Modern semi-transparent cards with backdrop blur
- **Smooth Animations**: AOS scroll animations and hover effects
- **Mobile-First Design**: Responsive layout that works on all devices

### 🔐 User Management
- **Secure Authentication**: Registration, login, and profile management
- **User Profiles**: Detailed profiles with interests, location, and eligibility criteria
- **Role-Based Access**: Admin and user roles with appropriate permissions
- **Account Settings**: Password change and profile updates

### 💰 Grant Management
- **Multi-Source Integration**: Grants from FundsforNGOs, HelloAlice, SBA.gov, and Grants.gov
- **Smart Matching Algorithm**: AI-powered grant matching based on user profiles
- **Comprehensive Grant Data**: Title, description, deadline, funding amount, eligibility
- **Real-Time Updates**: Fresh grant data from multiple sources

### 🤖 AI-Powered Matching System
- **ChatGPT Integration**: Advanced AI analysis using OpenAI API
- **Intelligent Matching**: Semantic understanding of user profiles and grant requirements
- **Fallback Algorithm**: Robust keyword matching when AI is unavailable
- **Smart Scoring**: 0-100% match scores with detailed reasoning
- **Personalized Recommendations**: AI-generated action items and urgency levels
- **Automated Pipeline**: Cron jobs for continuous grant discovery and matching

### 🔌 API & Integration
- **REST API**: Full API support with Django REST Framework
- **Web Scraping**: Automated data collection from grant sources
- **Admin Interface**: Complete admin panel for data management
- **Management Commands**: Custom Django commands for data population

### 📧 AI-Enhanced Email Notification System
- **Beautiful HTML Emails**: Professionally designed email templates with calming colors
- **AI-Powered Content**: Personalized recommendations and match analysis
- **Automated Notifications**: Real-time alerts for new grant matches with AI insights
- **Weekly Summaries**: Comprehensive weekly reports with AI-generated insights
- **User Preferences**: Customizable notification settings per user
- **Cron Job Integration**: Automated background processing for grant scraping and AI matching
- **Smart Templates**: Responsive HTML templates with AI-enhanced content
- **Match Scoring**: Visual match percentages and reasoning in emails

## 📋 Requirements

- **Python**: 3.8+ (Currently using Python 3.6+ for compatibility)
- **Django**: 3.2.25 (LTS version for stability)
- **Database**: SQLite (development) / PostgreSQL (production)
- **Frontend**: Bootstrap 5.3+ with custom CSS
- **AI Integration**: OpenAI API (optional - fallback algorithm included)
- **Browser**: Modern browsers with CSS Grid and Flexbox support

## 🛠️ Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd grant-matcher
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Database Setup

#### Development (SQLite - Default)
The application is configured to use SQLite by default for easy development setup. No additional database installation required.

#### Production (PostgreSQL - Optional)
For production deployment, PostgreSQL is recommended:

**Windows:**
- Download and install PostgreSQL from [postgresql.org](https://www.postgresql.org/download/windows/)

**macOS:**
```bash
brew install postgresql
brew services start postgresql
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
```

**Create Database:**
```bash
# Connect to PostgreSQL
psql -U postgres

# Create database
CREATE DATABASE grant_matcher_db;

# Create user (optional)
CREATE USER grant_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE grant_matcher_db TO grant_user;

# Exit PostgreSQL
\q
```

### 5. Environment Configuration (Optional)

For production deployment, create a `.env` file in the project root:

```env
# Database Configuration (PostgreSQL)
DB_NAME=grant_matcher_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432

# Django Secret Key
SECRET_KEY=your-secret-key-here

# Debug Mode (set to False in production)
DEBUG=True

# Allowed Hosts (comma-separated)
ALLOWED_HOSTS=localhost,127.0.0.1

        # Email Configuration (optional)
        EMAIL_HOST=smtp.gmail.com
        EMAIL_PORT=587
        EMAIL_USE_TLS=True
        EMAIL_HOST_USER=your-email@gmail.com
        EMAIL_HOST_PASSWORD=your-app-password

        # AI Configuration (optional - fallback works without it)
        OPENAI_API_KEY=your_openai_api_key_here
        OPENAI_MODEL=gpt-3.5-turbo
```

**Note**: For development, the application works out-of-the-box with SQLite and default settings.

### 6. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create Superuser

```bash
python manage.py createsuperuser
```

### 8. Populate Database with Sample Data

```bash
python manage.py populate_grants
```

### 9. Run Development Server

```bash
python manage.py runserver
```

Visit `http://localhost:8000` to access the application.

## 📁 Project Structure

```
grant_matcher/
├── grant_matcher/          # Main project settings
│   ├── __init__.py
│   ├── settings.py         # Django settings
│   ├── urls.py            # Main URL configuration
│   ├── wsgi.py
│   └── asgi.py
├── users/                  # User authentication app
│   ├── models.py          # UserProfile model
│   ├── views.py           # Authentication views
│   ├── forms.py           # User forms
│   ├── admin.py           # Admin configuration
│   └── urls.py            # User URLs
├── grants/                 # Grants management app
│   ├── models.py          # Grant and Match models
│   ├── views.py           # Grant views and API
│   ├── serializers.py     # API serializers
│   ├── admin.py           # Admin configuration
│   ├── urls.py            # Grant URLs
│   └── management/        # Management commands
│       └── commands/
│           └── populate_grants.py
        ├── notifications/          # AI-powered notification system
        │   ├── models.py          # Notification models
        │   ├── services.py        # Email and matching services
        │   ├── ai_service.py      # AI-powered matching service
        │   ├── admin.py           # Admin configuration
        │   └── management/        # Management commands
        │       └── commands/
        │           ├── run_notifications.py
        │           ├── test_notifications.py
        │           ├── demo_emails.py
        │           ├── ai_matching_cron.py
        │           ├── create_dummy_data.py
        │           ├── test_ai_matching.py
        │           └── setup_cron.py
├── scrapers/               # Web scraping modules
│   ├── __init__.py
│   ├── fundsforngos_scraper.py
│   ├── helloalice_scraper.py
│   ├── sba_scraper.py
│   └── grantsgov_scraper.py
├── templates/              # HTML templates
│   ├── base.html          # Base template
│   ├── users/             # User templates
│   ├── grants/            # Grant templates
│   └── emails/            # Email templates
├── static/                 # Static files (CSS, JS, images)
        ├── requirements.txt        # Python dependencies
        ├── manage.py              # Django management script
        ├── ER_DIAGRAM.md           # Entity Relationship Diagram
        ├── NOTIFICATION_SYSTEM.md  # Notification System Documentation
        └── AI_MATCHING_SETUP.md    # AI Matching System Setup Guide
```

## 🗄️ Database Schema

### UserProfile Model
- **user**: OneToOneField to Django User
- **role**: Choices (admin/user)
- **location**: String field
- **interests**: TextField for user interests
- **eligibility**: TextField for eligibility criteria
- **created_at/updated_at**: Timestamps

### Grant Model
- **id**: UUID Primary Key
- **title**: Grant title
- **source**: Source website (FundsforNGOs, HelloAlice, SBA.gov, Grants.gov)
- **link**: Grant application URL
- **description**: Detailed description
- **deadline**: Application deadline
- **funding_amount**: Funding amount range
- **eligibility**: Eligibility requirements
- **recipient_type**: Type of organization eligible
- **created_at/updated_at**: Timestamps

### Match Model
- **id**: UUID Primary Key
- **user**: ForeignKey to User
- **grant**: ForeignKey to Grant
- **match_score**: FloatField (0-1)
- **created_at**: Timestamp

### NotificationPreferences Model
- **user**: OneToOneField to User
- **email_notifications**: BooleanField for email preferences
- **new_match_notifications**: BooleanField for match alerts
- **deadline_reminders**: BooleanField for deadline alerts
- **weekly_summaries**: BooleanField for weekly reports
- **notification_frequency**: CharField with choices
- **created_at/updated_at**: Timestamps

### EmailNotification Model
- **id**: UUID Primary Key
- **user**: ForeignKey to User
- **subject**: CharField for email subject
- **body**: TextField for email content
- **html_body**: TextField for HTML content
- **status**: CharField with choices (sent/failed/pending)
- **sent_at**: DateTimeField for send timestamp
- **failed_reason**: TextField for error details
- **created_at**: Timestamp

## 🌐 API Endpoints

### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `POST /api/auth/logout/` - User logout

### Grants
- `GET /api/grants/` - List all grants
- `GET /api/grants/{id}/` - Get grant details
- `POST /api/generate-matches/` - Generate matches for user

### Matches
- `GET /api/matches/` - Get user's matches

## 🌐 Web Pages

### Authentication Pages
- `/` - Home (redirects to dashboard)
- `/register/` - User registration with modern form design
- `/login/` - User login with calming blue theme
- `/logout/` - User logout

### User Dashboard & Profile
- `/dashboard/` - Main dashboard with stats, profile, and recent grants
- `/profile/` - User profile management with lavender theme
- `/settings/` - Account settings with warm amber theme

### Grant Management
- `/grants/` - All grants list with full-screen grid layout
- `/grants/{id}/` - Individual grant details
- `/grants/matches/` - User's personalized matches

### Admin Interface
- `/admin/` - Django admin interface for data management

## 🎨 UI Design & Color Scheme

### Calming Color Palette
The application features a **serene ocean-themed color palette** designed to reduce user stress and improve focus:

- **Primary Blue**: `#6bb6ff` - Soft sky blue for primary actions
- **Calm Teal**: `#4ade80` - Gentle mint green for success states  
- **Lavender**: `#c084fc` - Soft purple for information
- **Mint Green**: `#86efac` - Fresh mint for accents
- **Sky Blue**: `#7dd3fc` - Light blue for secondary elements

### Design Features
- **Glassmorphism Effects**: Semi-transparent cards with backdrop blur
- **Smooth Gradients**: Gentle color transitions throughout the interface
- **Full-Screen Layout**: Utilizes entire screen width for optimal content display
- **Responsive Grid**: Adaptive column layouts (4 cols on XL, 2 on LG, 1 on mobile)
- **AOS Animations**: Scroll-triggered animations for enhanced user experience
- **Modern Typography**: Inter font family for clean, readable text

### Page-Specific Themes
- **Login**: Calm blue gradient header
- **Register**: Mint green gradient header  
- **Dashboard**: Calm blue hero section
- **Profile**: Lavender gradient header
- **Settings**: Warm amber gradient header

## 🔧 Management Commands

### Populate Grants
```bash
python manage.py populate_grants
```
Populates the database with sample grant data from all scraper sources.

### Run Notifications
```bash
python manage.py run_notifications
```
Runs the full notification pipeline: scrapes new grants, matches them to user interests, and sends email notifications.

### AI Matching Cron Job
```bash
python manage.py ai_matching_cron --dry-run
```
Enhanced AI-powered cron job with full pipeline: scraping, AI matching, and notifications.

### Create Dummy Data
```bash
python manage.py create_dummy_data --users 5 --grants 20
```
Creates comprehensive test data for AI matching system testing.

### Test AI Matching
```bash
python manage.py test_ai_matching --dry-run --verbose
```
Tests the AI matching system with detailed analysis and scoring.

### Setup Cron Jobs
```bash
python manage.py setup_cron --setup
```
Sets up automated cron jobs for production deployment.

### Test Notifications
```bash
python manage.py test_notifications
```
Tests the email notification system with sample data, creating a test user, grants, and attempting to send notifications.

### Demo Emails
```bash
python manage.py demo_emails
```
Generates HTML previews of the email templates without sending actual emails.

## 🚀 Deployment

### Production Settings

1. Set `DEBUG=False` in `.env`
2. Configure production database
3. Set up static file serving
4. Configure email settings
5. Set up SSL/HTTPS

### Environment Variables for Production

```env
DEBUG=False
SECRET_KEY=your-production-secret-key
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DB_NAME=production_db_name
DB_USER=production_db_user
DB_PASSWORD=production_db_password
DB_HOST=production_db_host
DB_PORT=5432
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License.

## 🆘 Support

For support and questions:
- Create an issue in the repository
- Contact the development team

## 🔮 Future Enhancements

### UI/UX Improvements
- **Dark Mode**: Toggle between light and dark themes
- **Custom Themes**: User-selectable color schemes
- **Advanced Animations**: More sophisticated micro-interactions
- **Accessibility**: WCAG 2.1 compliance improvements

### Functionality
- **Advanced AI Matching**: Machine learning-based matching with ChatGPT integration
- **Enhanced Email Notifications**: AI-powered personalized content and recommendations
- **Grant Tracking**: Application status tracking and reminders
- **Analytics Dashboard**: User engagement and AI match success metrics
- **Advanced Search**: AI-powered semantic search and filtering
- **Grant Favorites**: Save and organize preferred grants with AI insights
- **Real-time Notifications**: WebSocket-based instant notifications with AI analysis
- **Email Scheduling**: Customizable notification timing and frequency
- **AI Insights**: Detailed match reasoning and personalized action plans

### Technical
- **Mobile App**: React Native or Flutter mobile application
- **API Rate Limiting**: Implement rate limiting for API endpoints
- **Caching**: Redis-based caching for improved performance
- **Real-time Updates**: WebSocket integration for live updates
- **Multi-language Support**: Internationalization (i18n)
- **Progressive Web App**: PWA capabilities for offline access

## 📊 Database Schema

For detailed database schema and entity relationships, see [ER_DIAGRAM.md](ER_DIAGRAM.md).

For comprehensive information about the email notification system, see [NOTIFICATION_SYSTEM.md](NOTIFICATION_SYSTEM.md).

For complete AI matching system setup and usage, see [AI_MATCHING_SETUP.md](AI_MATCHING_SETUP.md).

For comprehensive system documentation, see [COMPLETE_SYSTEM_DOCS.md](COMPLETE_SYSTEM_DOCS.md).

### Quick Overview
- **User**: Django's built-in User model for authentication
- **UserProfile**: Extended user information (role, location, interests, eligibility)
- **Grant**: Grant information with UUID primary keys and multiple data sources
- **Match**: User-grant matching relationships with AI-powered scoring
- **NotificationPreferences Model**: User notification settings
- **EmailNotification Model**: Email tracking and status with AI enhancement data

### Key Relationships
- User ↔ UserProfile: One-to-One
- User ↔ Match: One-to-Many  
- Grant ↔ Match: One-to-Many
- User ↔ NotificationPreferences: One-to-One
- User ↔ EmailNotification: One-to-Many
- **AI Analysis**: Enhanced matching with semantic understanding

---

**Grant Matcher** - Connecting organizations with the right funding opportunities. 🎯

