from django.core.management import BaseCommand, call_command

from core.management.seeders.role_seeder import role_seeder
from core.management.seeders.tenant_seeder import tenant_seeder
from core.management.seeders.user_seeder import user_seeder


class Command(BaseCommand):
    def handle(self, *args, **options):
        tenant_seeder()
        role_seeder()
        user_seeder()

