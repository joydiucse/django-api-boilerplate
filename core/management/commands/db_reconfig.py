from django.core.management import BaseCommand, call_command


class Command(BaseCommand):
    def handle(self, *args, **options):
        call_command('db_drop_tables')
        call_command('db_migration')
        call_command('db_seed')

