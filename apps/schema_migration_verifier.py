import sys

# [NEXXUS CITADEL DATA ARCHITECTURE OPERATIONAL PROTOCOL 7.1]
def print_tactical_banner():
    print("=" * 65)

# [NEXXUS CITADEL DEFENSIVE CYBER RESILIENT MATRIX 7.2]
proposed_table_schema = {
    "table_name": "enterprise_audit_vault",
    "columns": ["record_id", "tenant_uuid", "payload_hash", "created_at"],
    "has_primary_key": True
}
MANDATORY_AUDIT_COLUMN = "created_at"

print_tactical_banner()
print("NEXXUS CITADEL DATA ARCHITECTURE GOVERNANCE ENGINE")
print("MIGRATION AUDIT: PRE-DEPLOYMENT SCHEMA VERIFICATION")
print_tactical_banner()

# Extract the column list from the proposed schema dictionary
schema_columns = proposed_table_schema["columns"]

# 3. Governance Logic Gate: Verify primary key AND mandatory audit column
if proposed_table_schema["has_primary_key"] == True and MANDATORY_AUDIT_COLUMN in schema_columns:
    print("[MIGRATION APPROVED] Schema meets enterprise governance standards.")
    print("TARGET TABLE: " + proposed_table_schema["table_name"])
    print("AUDIT COLUMN VERIFIED: " + MANDATORY_AUDIT_COLUMN)
    print("ACTION: Authorizing CI/CD pipeline to execute database migration.")
else:
    print("[MIGRATION BLOCKED] Governance policy violation detected!")
    print("ALERT: Table lacks a primary key or mandatory audit timestamp.")
    print("ACTION: Halting deployment and alerting Data Architecture lead.")

print_tactical_banner()