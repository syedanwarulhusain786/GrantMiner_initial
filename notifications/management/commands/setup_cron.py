"""
Cron job setup and management for Grant Matcher AI system
"""
import os
from django.core.management.base import BaseCommand
from django.conf import settings


class Command(BaseCommand):
    help = 'Setup and manage cron jobs for AI matching system'

    def add_arguments(self, parser):
        parser.add_argument(
            '--setup',
            action='store_true',
            help='Setup cron jobs for the AI matching system',
        )
        parser.add_argument(
            '--show',
            action='store_true',
            help='Show current cron job configuration',
        )
        parser.add_argument(
            '--remove',
            action='store_true',
            help='Remove cron jobs',
        )
        parser.add_argument(
            '--test',
            action='store_true',
            help='Test cron job execution',
        )

    def handle(self, *args, **options):
        if options['setup']:
            self.setup_cron_jobs()
        elif options['show']:
            self.show_cron_jobs()
        elif options['remove']:
            self.remove_cron_jobs()
        elif options['test']:
            self.test_cron_jobs()
        else:
            self.stdout.write(
                self.style.WARNING('Please specify an action: --setup, --show, --remove, or --test')
            )

    def setup_cron_jobs(self):
        """Setup cron jobs for AI matching system"""
        self.stdout.write(
            self.style.SUCCESS('⚙️ Setting up cron jobs for AI matching system...')
        )

        # Get project directory
        project_dir = settings.BASE_DIR
        manage_py = os.path.join(project_dir, 'manage.py')
        
        # Get Python path
        python_path = os.sys.executable

        # Cron job entries
        cron_jobs = [
            {
                'schedule': '0 6 * * *',  # Daily at 6 AM
                'description': 'Daily AI matching and notifications',
                'command': f'cd {project_dir} && {python_path} {manage_py} ai_matching_cron --ai-enabled --match-threshold 0.6'
            },
            {
                'schedule': '0 2 * * *',  # Daily at 2 AM
                'description': 'Daily grant scraping',
                'command': f'cd {project_dir} && {python_path} {manage_py} ai_matching_cron --scrape-only'
            },
            {
                'schedule': '0 8 * * 1',  # Weekly on Monday at 8 AM
                'description': 'Weekly summary emails',
                'command': f'cd {project_dir} && {python_path} {manage_py} ai_matching_cron --weekly-summary'
            },
            {
                'schedule': '0 10 * * *',  # Daily at 10 AM
                'description': 'AI matching only (no scraping)',
                'command': f'cd {project_dir} && {python_path} {manage_py} ai_matching_cron --match-only --ai-enabled'
            }
        ]

        # Create cron job file
        cron_file = os.path.join(project_dir, 'grant_matcher_cron.txt')
        
        with open(cron_file, 'w') as f:
            f.write('# Grant Matcher AI System Cron Jobs\n')
            f.write('# Generated automatically - DO NOT EDIT MANUALLY\n\n')
            
            for job in cron_jobs:
                f.write(f'# {job["description"]}\n')
                f.write(f'{job["schedule"]} {job["command"]}\n\n')

        self.stdout.write(f'✅ Cron jobs configuration saved to: {cron_file}')
        self.stdout.write('\n📋 Cron Jobs Created:')
        
        for job in cron_jobs:
            self.stdout.write(f'   {job["schedule"]} - {job["description"]}')

        self.stdout.write('\n🔧 To install these cron jobs, run:')
        self.stdout.write(f'   crontab {cron_file}')
        self.stdout.write('\n📖 To view current cron jobs:')
        self.stdout.write('   crontab -l')
        self.stdout.write('\n⚠️ Make sure to set up environment variables:')
        self.stdout.write('   - OPENAI_API_KEY')
        self.stdout.write('   - EMAIL_HOST_USER')
        self.stdout.write('   - EMAIL_HOST_PASSWORD')

    def show_cron_jobs(self):
        """Show current cron job configuration"""
        self.stdout.write(
            self.style.SUCCESS('📋 Current Cron Job Configuration:')
        )

        project_dir = settings.BASE_DIR
        cron_file = os.path.join(project_dir, 'grant_matcher_cron.txt')
        
        if os.path.exists(cron_file):
            with open(cron_file, 'r') as f:
                content = f.read()
                self.stdout.write(content)
        else:
            self.stdout.write(
                self.style.WARNING('No cron configuration file found. Run --setup first.')
            )

        # Show current system cron jobs
        self.stdout.write('\n🖥️ Current System Cron Jobs:')
        os.system('crontab -l 2>/dev/null || echo "No cron jobs found"')

    def remove_cron_jobs(self):
        """Remove cron jobs"""
        self.stdout.write(
            self.style.WARNING('🗑️ Removing Grant Matcher cron jobs...')
        )

        # Remove cron jobs that contain our project path
        project_dir = settings.BASE_DIR
        os.system(f'crontab -l 2>/dev/null | grep -v "{project_dir}" | crontab -')

        self.stdout.write('✅ Grant Matcher cron jobs removed!')
        self.stdout.write('📋 Remaining cron jobs:')
        os.system('crontab -l 2>/dev/null || echo "No cron jobs found"')

    def test_cron_jobs(self):
        """Test cron job execution"""
        self.stdout.write(
            self.style.SUCCESS('🧪 Testing cron job execution...')
        )

        # Test each command
        test_commands = [
            {
                'name': 'AI Matching (Dry Run)',
                'command': 'ai_matching_cron --dry-run --ai-enabled'
            },
            {
                'name': 'Grant Scraping (Dry Run)',
                'command': 'ai_matching_cron --scrape-only'
            },
            {
                'name': 'Weekly Summary (Dry Run)',
                'command': 'ai_matching_cron --weekly-summary --dry-run'
            }
        ]

        for test in test_commands:
            self.stdout.write(f'\n🧪 Testing: {test["name"]}')
            try:
                from django.core.management import call_command
                call_command(test['command'].split()[0], *test['command'].split()[1:])
                self.stdout.write(f'✅ {test["name"]} - SUCCESS')
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'❌ {test["name"]} - FAILED: {str(e)}')
                )

        self.stdout.write('\n✅ Cron job testing completed!')
