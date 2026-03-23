import os
import json
from hashing import generate_file_hash

def generate_manifest(directory, output_path="output/metadata.json"):
    manifest = {}
    os.makedirs("output", exist_ok=True)

    for root, dirs, files in os.walk(directory):
        for file in files:
            filepath = os.path.join(root, file)

            if file == "metadata.json":
                continue

            manifest[file] = generate_file_hash(filepath)

    with open(output_path, "w") as f:
        json.dump(manifest, f, indent=4)

    print("Manifest generated.")

def check_integrity(manifest_path="receiver_side/metadata.json"):
    with open(manifest_path, "r") as f:
        manifest = json.load(f)

    for filepath, original_hash in manifest.items():
        full_path = os.path.join("receiver_side", filepath)
        if not os.path.exists(full_path):
            print(f"[MISSING] {full_path}")
            continue

        current_hash = generate_file_hash(full_path)
        if current_hash != original_hash:
            print(f"[MODIFIED] {full_path}")
        else:
            print(f"[OK] {full_path}")

