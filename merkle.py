import hashlib
import os

# Step 1: Hash a file
def hash_file(filepath):
    hasher = hashlib.sha1()
    with open(filepath, 'rb') as f:
        while chunk := f.read(4096):
            hasher.update(chunk)
    return hasher.hexdigest()

# Step 2: Build Merkle Tree
def build_merkle_tree(file_paths):
    hashes = [hash_file(fp) for fp in file_paths]

    print("\nFile Hashes:")
    for f, h in zip(file_paths, hashes):
        print(f"{f}: {h}")

    # Step 3: Combine hashes
    while len(hashes) > 1:
        new_level = []

        for i in range(0, len(hashes), 2):
            if i + 1 < len(hashes):
                combined = hashes[i] + hashes[i+1]
            else:
                combined = hashes[i] + hashes[i]  # if odd

            new_hash = hashlib.sha1(combined.encode()).hexdigest()
            new_level.append(new_hash)

        hashes = new_level

    return hashes[0]

# Main program
if __name__ == "__main__":
    folder = input("Enter folder path: ")

    files = [os.path.join(folder, f) for f in os.listdir(folder)]

    root_hash = build_merkle_tree(files)

    print("\nTop Hash (Root):", root_hash)