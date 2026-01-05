from acl import check_acl
from rbac import check_rbac
from abac import check_abac

tests = [
    ("alice", "report1", "read"),
    ("bob", "report1", "write"),
    ("eve", "report2", "read"),
]

print("=== ACL ===")
for u, r, a in tests:
    print(u, r, a, "->", check_acl(u, r, a))

print("\n=== RBAC ===")
for u, r, a in tests:
    print(u, a, "->", check_rbac(u, a))

print("\n=== ABAC ===")
for u, r, a in tests:
    print(u, r, a, "->", check_abac(u, r, a))
