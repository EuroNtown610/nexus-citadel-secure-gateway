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
create_baseline(monitored_files)
