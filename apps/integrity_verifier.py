import hashlib
import json

def generate_hash(file_path):
    hasher = hashlib.sha256()
    with open(file_path, 'rb') as f:
        hasher.update(f.read())
    return(hasher.hexdigest())
monitored_files = ['sample_data.txt', 'config.txt']
def create_baseline(file_list):
    baseline = {}
    for file in file_list:
        baseline[file] = generate_hash(file)
    with open('baseline.json', 'w') as f:
        json.dump(baseline, f, indent=4)
# create_baseline(monitored_files)
def verify_integrity():
    with open('baseline.json', 'r') as f:
        saved_baseline = json.load(f)
    for file_path, expected_hash in saved_baseline.items():
        try:
            current_hash = generate_hash(file_path)
            if current_hash == expected_hash:
                print(f'OK, {file_path}')
            else:
                print(f'[WARNING] Tamper detected on, {file_path}')
        except FileNotFoundError:
            print(f'[CRITICAL] File missing:, {file_path}')
verify_integrity()