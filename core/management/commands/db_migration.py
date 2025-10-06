import os
import glob

from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.conf import settings

class Command(BaseCommand):
    help = "Deletes all migration files (except __init__.py) from all Django apps."

    def handle(self, *args, **options):
        base_dir = settings.BASE_DIR
        apps_dir = [d for d in os.listdir(base_dir) if os.path.isdir(os.path.join(base_dir, d))]

        deleted_files = []

        for app in apps_dir:
            migration_path = os.path.join(base_dir, app, "migrations")
            if os.path.exists(migration_path):
                migration_files = glob.glob(os.path.join(migration_path, "*.py"))
                for file_path in migration_files:
                    if not file_path.endswith("__init__.py"):
                        os.remove(file_path)
                        deleted_files.append(file_path)

        if deleted_files:
            self.stdout.write(self.style.SUCCESS(f"✅ Deleted {len(deleted_files)} migration files:"))
            for file in deleted_files:
                self.stdout.write(f" - {file}")
        else:
            self.stdout.write(self.style.WARNING("⚠️ No migration files found to delete."))

        self.stdout.write(self.style.SUCCESS("🎯 Migration cleanup complete!"))


        # New Migrations
        call_command('makemigrations', 'core')
        call_command('migrate')

        print("Migration cleanup complete!")