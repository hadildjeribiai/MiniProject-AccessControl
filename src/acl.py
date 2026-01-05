# ACL — Access Control Lists

# Permissions defined per resource, per user
acl = {
    "report1": {
        "alice": ["read", "write"],
        "bob": ["read"]
    },
    "report2": {
        "eve": ["read"],
        "alice": ["read"]
    }
}

def check_acl(user: str, resource: str, action: str) -> bool:
    """Check access using resource-specific ACL tables."""
    if resource not in acl:
        return False

    permissions = acl[resource].get(user, [])
    return action in permissions
