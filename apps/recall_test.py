approved_ports = [22, 80, 443]

detected_ports = [22, 23, 80, 443, 3389]
print('-' * 35)
print('=== NETWORK PORT AUDIT REPORT ===')
def audit_ports(approved_ports, detected_ports):
    for ports in detected_ports:
        if ports not in approved_ports:
            print("ALERT: Unauthorized port " + str(ports))
        else:
            print("OK: Authorized port " + str(ports))
audit_ports(approved_ports, detected_ports)
print('-' * 35)
print('=== AUDIT COMPLETE ===')