# RBAC — Role Based Access Control

roles = {
    "admin": ["read", "write", "delete"],
    "doctor": ["read", "write"],
    "student": ["read"]
}

user_roles = {
    "alice": "admin",
    "bob": "doctor",
    "eve": "student"
}


def check_rbac(user: str, action: str) -> bool:
    """Check access by looking at the user role."""
    role = user_roles.get(user)
    if not role:
        return False
    return action in roles.get(role, [])

