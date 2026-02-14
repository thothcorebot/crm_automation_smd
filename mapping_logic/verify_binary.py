import json
import os
import subprocess
import hashlib

def get_sha256(file_path):
    sha256_hash = hashlib.sha256()
    with open(file_path,"rb") as f:
        for byte_block in iter(lambda: f.read(4096),b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

ledger_path = "shadow_vault/pdf_diff/results/mapping_ledger.json"
hs_base = "/Users/claw/Downloads/Original Reports/HubSpot/"
sf_base = "/Users/claw/Downloads/Original Reports/SalesForce/"
output_path = "shadow_vault/pdf_diff/results/BINARY_VERIFICATION_REPORT.json"

with open(ledger_path, 'r') as f:
    data = json.load(f)

verification_results = {
    "identical_count": 0,
    "mismatch_count": 0,
    "details": []
}

matches = data.get("matches", {})

for match_key, paths in matches.items():
    # Ledger structure: paths['hs']['Agency Name'][0]
    agency_hs = list(paths['hs'].keys())[0]
    file_hs = paths['hs'][agency_hs][0]
    
    agency_sf = list(paths['sf'].keys())[0]
    file_sf = paths['sf'][agency_sf][0]
    
    path_hs = os.path.join(hs_base, file_hs)
    path_sf = os.path.join(sf_base, file_sf)
    
    hash_hs = get_sha256(path_hs)
    hash_sf = get_sha256(path_sf)
    
    is_identical = (hash_hs == hash_sf)
    
    if is_identical:
        verification_results["identical_count"] += 1
    else:
        verification_results["mismatch_count"] += 1
        
    verification_results["details"].append({
        "agency": agency_hs,
        "identical": is_identical,
        "hs_file": file_hs,
        "sf_file": file_sf,
        "hash": hash_hs if is_identical else {"hs": hash_hs, "sf": hash_sf}
    })

with open(output_path, 'w') as f:
    json.dump(verification_results, f, indent=4)

print(f"REPORT GENERATED: {output_path}")
print(f"Identical: {verification_results['identical_count']}")
print(f"Mismatches: {verification_results['mismatch_count']}")
