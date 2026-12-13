approved_ports = [22, 80, 443]

detected_ports = [22, 23, 80, 443, 3389]
print('-' * 35)
print('=== NETWORK PORT AUDIT REPORT ===')
def audit_ports(approved_ports, detected_ports):
    authorized_found = []
    unauthorized_found = []
    for ports in detected_ports:
        if ports not in approved_ports:
            unauthorized_found.append(ports)
        else:
            authorized_found.append(ports)
    print("Authorized ports " + str(authorized_found))
    print("Unauthorized ports " + str(unauthorized_found))
    print("Total Threats Detected: " + str(len(unauthorized_found)))
audit_ports(approved_ports, detected_ports)
print('-' * 35)
print('=== AUDIT COMPLETE ===')