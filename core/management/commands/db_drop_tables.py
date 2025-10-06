from django.core.management.base import BaseCommand
from django.db import connection


class Command(BaseCommand):
    help = 'Drops all tables from the database'

    def handle(self, *args, **options):
        with connection.cursor() as cursor:
            if connection.vendor == 'postgresql':
                # For PostgreSQL, we need to handle this differently
                # First, get all table names
                table_names = connection.introspection.table_names()
                
                if table_names:
                    # Drop all tables in a single command with CASCADE
                    tables_list = ', '.join([f'"{table}"' for table in table_names])
                    self.stdout.write(f'Dropping tables: {tables_list}')
                    cursor.execute(f'DROP TABLE IF EXISTS {tables_list} CASCADE;')
                    
                    # Also drop any sequences that might be left behind
                    cursor.execute("""
                        DO $$ DECLARE
                            r RECORD;
                        BEGIN
                            FOR r IN (SELECT sequencename FROM pg_sequences WHERE schemaname = 'public') LOOP
                                EXECUTE 'DROP SEQUENCE IF EXISTS ' || quote_ident(r.sequencename) || ' CASCADE;';
                            END LOOP;
                        END $$;
                    """)
                    
            elif connection.vendor == 'sqlite':
                # For SQLite
                cursor.execute('PRAGMA foreign_keys = OFF;')
                table_names = connection.introspection.table_names()
                
                for table_name in table_names:
                    self.stdout.write(f'Dropping table {table_name}...')
                    cursor.execute(f'DROP TABLE IF EXISTS "{table_name}";')
                    
                cursor.execute('PRAGMA foreign_keys = ON;')
                
            elif connection.vendor == 'mysql':
                # For MySQL
                cursor.execute('SET FOREIGN_KEY_CHECKS = 0;')
                table_names = connection.introspection.table_names()
                
                for table_name in table_names:
                    self.stdout.write(f'Dropping table {table_name}...')
                    cursor.execute(f'DROP TABLE IF EXISTS `{table_name}` CASCADE;')
                    
                cursor.execute('SET FOREIGN_KEY_CHECKS = 1;')
            else:
                self.stdout.write(self.style.ERROR(f'Unsupported database vendor: {connection.vendor}'))
                return

        self.stdout.write(self.style.SUCCESS('All tables dropped successfully!'))
