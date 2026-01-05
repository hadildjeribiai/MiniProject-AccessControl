# ACL — Access Control Lists

documents = {
    "report1": {
        "acl": {
            "alice": ["read", "write", "delete"],
            "bob": ["read"]
        }
    },
    "report2": {
        "acl": {
            "bob": ["read", "write"],
            "eve": ["read"]
        }
    }
}


def check_acl(user: str, resource: str, action: str) -> bool:
    """Check access based on ACL stored on each resource."""
    perms = documents.get(resource, {}).get("acl", {})
    return action in perms.get(user, [])
