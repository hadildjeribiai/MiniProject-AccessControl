# ABAC — Attribute Based Access Control

users = {
    "alice": {"department": "IT"},
    "bob": {"department": "Clinic"},
    "eve": {"department": "IT"}
}

documents = {
    "report1": {"sensitivity": "confidential", "department": "IT"},
    "report2": {"sensitivity": "normal", "department": "Clinic"}
}


def check_abac(user: str, resource: str, action: str) -> bool:
    """Check access based on attributes of user + resource."""
    u = users.get(user)
    d = documents.get(resource)

    if not u or not d:
        return False

    # Rule 1: confidential → same department AND read only
    if d["sensitivity"] == "confidential":
        return u["department"] == d["department"] and action == "read"

    # Rule 2: normal → same department can read or write
    if d["sensitivity"] == "normal":
        return u["department"] == d["department"]

    return False
