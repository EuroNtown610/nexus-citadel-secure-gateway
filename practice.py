# --- STEP 1: INITIALIZE VALIDATION LOGIC ---

def start_validator():
    """Launches the core security data validation loop."""
    print("=== NEXXUS CITADEL DATA VALIDATION ENGINE ===")
    print("System status: ACTIVE // SECURE\n")

# --- STEP 2: CAPTURE AND CLEANSE RAW SOCKET STREAMS ---
while True:
    # Request data from the terminal session
    raw_input_string = input("Enter payload to audit (or type 'exit' to quit): ")

    # Strip leading/trailing whitespaces to sanitize charecters traveling over the socket
    clean_payload = raw_input_string.strip()

    # Check for termination command
    if clean_payload.lower() == "exit":
        print("\nShutting down engine... Status: SECURE")
        break
    # Trap empty or malicious null entries upfront
    if not clean_payload:
        print("[!] Error: Null payload detected. Input cannot be empty.\n")
        continue

    # --- STEP 3: ENFORCE LENGTH AND CONTENT CHARECTER CHECKS ---
    # Restrict payload sizes to protect internal backend buffer allocations
    if len(clean_payload) < 4 or len(clean_payload) > 16:
        print(f"[!] REJECTED: Payload length ({len(clean_payload)}) our of safe bounds (4-16 chars).\n")
        continue

    # Ensure only safe alphanumeric characters pass through the Logic gate
    if not clean_payload.isalnum():
        print("[!] REJECTED: Special characters or illegal symbols detected. Alphanumeric only.\n")
        continue

    # If payload clears all validation layers, pass it to the secure zone
    print(f"[+] PASS ACCEPTED: Payload '{clean_payload}' verified and securely staged.\n")

    # --- STEP 4: SYSTEM DRIVER PROTOCOL ---

    if __name__ == "__main__":
        # Execute the primary validation layer
        start_validator()