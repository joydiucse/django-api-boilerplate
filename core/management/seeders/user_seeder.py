from core.models import Tenant, Role, User


def user_seeder():
    data = [
        {
            "name": "Joynal Abedin",
            "email": "joynal.abedin@nexdecade.com",
            "password": "Developer#1",
            "scope": "system",
            "role": Role.objects.get(id=1),
        },
        {
            "name": "Demo User",
            "email": "example@nexdecade.com",
            "password": "Developer#1",
            "scope": "tenant",
            "role": Role.objects.get(id=3),
            "tenant": Tenant.objects.get(id=1),
        }

    ]

    for item in data:
        User.objects.create(**item)
    print("Users successfully seeded.")

