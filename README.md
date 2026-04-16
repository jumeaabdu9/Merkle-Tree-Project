# Merkle Hash Tree for Integrity Check of Files

## 1. Project Description
This project builds a Merkle Hash Tree using Python. It takes multiple 
files,
creates a hash for each file, and combines them into one final hash called
the Top Hash (Root Hash).

## 2. Tools Used
- Python programming language
- hashlib library (SHA1 hashing)

## 3. How It Works
- Each file is read by the program
- A hash is created for each file using SHA1
- Hashes are combined in pairs going up the tree
- This process continues until one final hash is created
- The final hash is called the Top Hash

## 4. How to Run
```bash
python3 merkle.py
```
Enter the folder path containing your files when prompted.

## 5. Testing
Run the program with multiple files. The program automatically:
- Computes the Top Hash before modification
- Modifies a file
- Recomputes the Top Hash after modification
- Shows INTEGRITY CHECK FAILED if hashes do not match

## 6. Result
The program successfully detects any change in files.
If one file is modified, the Top Hash becomes different.

## 7. Conclusion
This project shows how Merkle Tree is used to check data integrity.
It is useful in security systems to detect unauthorized file changes.
