from core.models import Permission, Role, Tenant


def permissions_seeder():
    data = [
        {
            "scope": "system",
            "module_name": "User Management",
            "permissions": [
                {"label": "View", "name": "user.view"},
                {"label": "Add", "name": "user.add"},
                {"label": "Edit", "name": "user.edit"},
                {"label": "Delete", "name": "user.delete"},
                {"label": "Change Status", "name": "user.change_status"}
            ]
        },
        {
            "scope": "system",
            "module_name": "Tenant Management",
            "permissions": [
                {"label": "View", "name": "tenant.view"},
                {"label": "Add", "name": "tenant.add"},
                {"label": "Edit", "name": "tenant.edit"},
                {"label": "Delete", "name": "tenant.delete"},
                {"label": "Change Status", "name": "tenant.change_status"}
            ]
        },
        {
            "scope": "system",
            "module_name": "Role Management",
            "permissions": [
                {"label": "View", "name": "role.view"},
                {"label": "Add", "name": "role.add"},
                {"label": "Edit", "name": "role.edit"},
                {"label": "Delete", "name": "role.delete"},
                {"label": "Change Status", "name": "role.change_status"}
            ]
        }
    ]

    for item in data:
        Permission.objects.create(**item)

    print("Permissions successfully seeded.")

def role_seeder():
    permissions_seeder()

    data = [
        {
            "scope": "system",
            "name": "Super Admin",
            "description": "Full access to all system features",
            "has_full_access": True,
            "permissions": []  # empty since full access
        },
        {
            "scope": "system",
            "name": "Admin",
            "description": "Admin access to users, tenants, and roles",
            "has_full_access": False,
            "permissions": [
                "user.view", "user.add", "user.edit", "user.delete", "user.change_status",
                "tenant.view", "tenant.add", "tenant.edit", "tenant.delete", "tenant.change_status",
                "role.view", "role.add", "role.edit", "role.delete", "role.change_status"
            ]
        },
        {
            "scope": "tenant",
            "tenant": Tenant.objects.get(id=1),
            "name": "Super Admin",
            "has_full_access": True,
            "permissions": []
        },
        {
            "scope": "tenant",
            "tenant": Tenant.objects.get(id=1),
            "name": "Tenant Manager",
            "description": "Manage tenant-specific resources",
            "has_full_access": False,
            "permissions": [
                "user.view", "user.add", "user.edit", "user.delete",
                "role.view", "role.add", "role.edit"
            ]
        },
        {
            "scope": "tenant",
            "tenant": Tenant.objects.get(id=1) ,
            "name": "Viewer",
            "description": "Read-only access",
            "has_full_access": False,
            "permissions": [
                "user.view", "tenant.view", "role.view"
            ]
        }
    ]

    for item in data:
        Role.objects.create(**item)

    print("Roles successfully seeded.")
