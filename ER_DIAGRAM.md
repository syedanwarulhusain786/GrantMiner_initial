# Grant Matcher - Entity Relationship Diagram

## Database Schema Overview

**AI-Powered Grant Matching System** - Advanced entity relationships with intelligent matching capabilities.

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│      User       │    │   UserProfile   │    │      Grant      │
├─────────────────┤    ├─────────────────┤    ├─────────────────┤
│ id (PK)         │    │ id (PK)         │    │ id (PK) UUID    │
│ username        │◄───┤ user (FK)       │    │ title           │
│ email           │    │ role            │    │ source          │
│ first_name      │    │ location        │    │ link            │
│ last_name       │    │ interests       │    │ description    │
│ password        │    │ eligibility     │    │ deadline       │
│ date_joined     │    │ created_at      │    │ funding_amount │
│ is_active       │    │ updated_at      │    │ eligibility    │
│ is_staff        │    └─────────────────┘    │ recipient_type │
│ is_superuser    │                          │ created_at     │
└─────────────────┘                          │ updated_at     │
        │                                    └─────────────────┘
        │                                             │
        │                                             │
        └─────────────────────────────────────────────┼─┐
                                                      │ │
                                               ┌─────────────────┐
                                               │      Match      │
                                               ├─────────────────┤
                                               │ id (PK) UUID    │
                                               │ user (FK)       │◄──┘
                                               │ grant (FK)      │
                                               │ match_score     │
                                               │ created_at      │
                                               └─────────────────┘
```

## Relationships

1. **User ↔ UserProfile**: One-to-One relationship
   - Each user has exactly one profile
   - Profile extends user information with role, location, interests, and eligibility

2. **User ↔ Match**: One-to-Many relationship
   - One user can have multiple matches
   - Each match belongs to one user
   - Related name: `matches`

3. **Grant ↔ Match**: One-to-Many relationship
   - One grant can be matched with multiple users
   - Each match references one grant
   - Related name: `matches`

## Model Details

### User Model (Django Built-in)
- **Primary Key**: Auto-incrementing integer
- **Fields**: username, email, first_name, last_name, password, date_joined, is_active, is_staff, is_superuser
- **Purpose**: Authentication and basic user information

### UserProfile Model
- **Primary Key**: Auto-incrementing integer
- **Foreign Key**: user (OneToOneField to User)
- **Fields**:
  - `role`: CharField with choices (admin/user)
  - `location`: CharField (max 255 chars)
  - `interests`: TextField for comma-separated interests
  - `eligibility`: TextField for eligibility criteria
  - `created_at`: DateTimeField (auto_now_add)
  - `updated_at`: DateTimeField (auto_now)

### Grant Model
- **Primary Key**: UUID (auto-generated)
- **Fields**:
  - `title`: CharField (max 500 chars)
  - `source`: CharField with choices (FundsforNGOs, HelloAlice, SBA.gov, Grants.gov)
  - `link`: URLField
  - `description`: TextField
  - `deadline`: DateField (optional)
  - `funding_amount`: CharField (max 100 chars, optional)
  - `eligibility`: CharField (max 1000 chars)
  - `recipient_type`: CharField (max 200 chars)
  - `created_at`: DateTimeField (auto_now_add)
  - `updated_at`: DateTimeField (auto_now)

### Match Model
- **Primary Key**: UUID (auto-generated)
- **Foreign Keys**: 
  - `user`: ForeignKey to User
  - `grant`: ForeignKey to Grant
- **Fields**:
  - `match_score`: FloatField (0-1 range)
  - `created_at`: DateTimeField (auto_now_add)
- **Constraints**: Unique constraint on (user, grant) combination

## Key Features

- **UUID Primary Keys**: Grant and Match models use UUID for better security and scalability
- **AI-Enhanced Matching**: Intelligent matching with ChatGPT integration and fallback algorithms
- **Timestamps**: Automatic created_at and updated_at fields on all models
- **Foreign Key Constraints**: Proper referential integrity with CASCADE delete
- **Unique Constraints**: Match model prevents duplicate user-grant combinations
- **Choice Fields**: Role and source fields use predefined choices for data consistency
- **Text Fields**: Flexible text storage for descriptions, interests, and eligibility
- **URL Fields**: Proper URL validation for grant links
- **Date Fields**: Date handling for deadlines with optional null values
- **AI Analysis Data**: Enhanced matching with semantic understanding and scoring

## Database Configuration

### Current Setup
- **Database**: SQLite (development) / PostgreSQL (production ready)
- **ORM**: Django ORM with migrations
- **Admin Interface**: Full Django admin integration
- **API**: Django REST Framework serializers
- **AI Integration**: OpenAI ChatGPT API with fallback algorithms
- **Email System**: AI-enhanced HTML email templates
- **Cron Jobs**: Automated AI matching and notification pipeline

### Migration Commands
```bash
python manage.py makemigrations
python manage.py migrate
```

## Data Sources Integration

The Grant model integrates with multiple data sources with AI-enhanced processing:
- **FundsforNGOs**: NGO-focused grants with AI analysis
- **HelloAlice**: Small business grants with intelligent matching
- **SBA.gov**: Small Business Administration grants with AI insights
- **Grants.gov**: Federal government grants with semantic understanding

Each grant record tracks its source for proper attribution, filtering, and AI-powered matching analysis.

