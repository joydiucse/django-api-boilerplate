from core.models import Tenant

def tenant_seeder():
    data = [
        {
            "name": "Demo Tenant",
            "short_name": "Demo",
            "slug": "demo",
            "is_active": True
        },
        {
            "name": "Nexdecade Technology",
            "short_name": "Nexdecade",
            "slug": "nexdecade",
            "is_active": True
        }
    ]

    for item in data:
        Tenant.objects.create(**item)
    print("Tenants successfully seeded.")
# Run the seeder
tenant_seeder()
