from core.models import Tenant

def tenant_seeder():
    data = [
        {
            "name": "System Tenant",
            "short_name": "system",
            "slug": "system",
            "is_active": True
        },
        {
            "name": "Tenant A",
            "short_name": "tenant_a",
            "slug": "tenant-a",
            "is_active": True
        },
        {
            "name": "Tenant B",
            "short_name": "tenant_b",
            "slug": "tenant-b",
            "is_active": True
        }
    ]

    for item in data:
        Tenant.objects.create(**item)
    print("Tenants successfully seeded.")
# Run the seeder
tenant_seeder()
