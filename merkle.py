import hashlib
import os
import sys

# 
─────────────────────────────────────────────
# Merkle Hash Tree for File Integrity Checking
# Uses SHA1 for hashing individual files and
# combining pairs of hashes up the tree.
# 
─────────────────────────────────────────────

def hash_file(filepath):
    """Hash a single file using SHA1."""
    hasher = hashlib.sha1()
    with open(filepath, 'rb') as f:
        while chunk := f.read(4096):
            hasher.update(chunk)
    return hasher.hexdigest()

def build_merkle_tree(file_paths):
    """
    Build a Merkle Tree from a list of file paths.
    Returns the Top Hash (root hash).
    """
    if not file_paths:
        print("No files found.")
        return None

    # Sort files so order is always consistent
    file_paths = sorted(file_paths)

    # Level 0 - Hash each file
    hashes = [hash_file(fp) for fp in file_paths]

    print("\n📄 File Hashes (Leaf Nodes):")
    for f, h in zip(file_paths, hashes):
        print(f"  {os.path.basename(f)}: {h}")

    # Build tree level by level
    level = 1
    while len(hashes) > 1:
        new_level = []
        print(f"\n🌿 Level {level} Hashes:")

        for i in range(0, len(hashes), 2):
            left = hashes[i]
            right = hashes[i + 1] if i + 1 < len(hashes) else hashes[i]  # 
duplicate if odd
            combined = left + right
            new_hash = hashlib.sha1(combined.encode()).hexdigest()
            new_level.append(new_hash)
            print(f"  Hash({i},{i+1}): {new_hash}")

        hashes = new_level
        level += 1

    return hashes[0]

def demonstrate_tampering(folder):
    """
    Show that Top Hash changes when a file is modified.
    """
    files = [os.path.join(folder, f)
             for f in os.listdir(folder)
             if os.path.isfile(os.path.join(folder, f))]

    if not files:
        print("No files found in folder.")
        return

    print("=" * 55)
    print("         MERKLE TREE - FILE INTEGRITY CHECK")
    print("=" * 55)
    print(f"Total files found: {len(files)}")

    # Step 1: Compute original Top Hash
    print("\n🔒 BEFORE MODIFICATION:")
    original_hash = build_merkle_tree(files)
    print(f"\n✅ Top Hash (Original): {original_hash}")

    # Step 2: Tamper with the first file
    tampered_file = sorted(files)[0]
    print(f"\n⚠️  Tampering with file: {os.path.basename(tampered_file)}")
    with open(tampered_file, 'a') as f:
        f.write("\n[TAMPERED DATA]")

    # Step 3: Recompute Top Hash
    print("\n🔓 AFTER MODIFICATION:")
    new_hash = build_merkle_tree(files)
    print(f"\n❌ Top Hash (After Tamper): {new_hash}")

    # Step 4: Compare
    print("\n" + "=" * 55)
    if original_hash != new_hash:
        print("🚨 INTEGRITY CHECK FAILED! File was modified.")
    else:
        print("✅ Integrity check passed. No changes detected.")
    print("=" * 55)

    # Step 5: Restore the tampered file
    with open(tampered_file, 'r') as f:
        content = f.read()
    with open(tampered_file, 'w') as f:
        f.write(content.replace("\n[TAMPERED DATA]", ""))
    print("\n🔁 File restored to original.")

# 
─────────────────────────────────────────────
# Main Entry Point
# 
─────────────────────────────────────────────
if __name__ == "__main__":
    folder = input("Enter folder path containing files: ").strip()

    if not os.path.isdir(folder):
        print("❌ Invalid folder path.")
        sys.exit(1)

    demonstrate_tampering(folder)
