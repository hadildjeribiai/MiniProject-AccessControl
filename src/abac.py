# ABAC — Attribute Based Access Control

# User attributes
users = [
    { "username": "alice", "department": "IT" },
    { "username": "bob", "department": "Clinic" },
    { "username": "eve", "department": "IT" }
]

# Convert to dictionary for fast lookup
user_attributes = {u["username"]: u for u in users}

# Resource attributes (example)
resources = {
    "report1": {"department": "IT"},
    "report2": {"department": "Clinic"}
}

def check_abac(user: str, resource: str, action: str) -> bool:
    """
    Access is granted if:
      - user exists
      - resource exists
      - the user's department matches the resource department
      - allowed actions are read or write
    """
    u = user_attributes.get(user)
    r = resources.get(resource)

    if not u or not r:
        return False

    # Policy rule (example policy)
    if u["department"] == r["department"]:
        return action in ["read", "write"]

    return False

