# 🔒 File Encryptor Tool
A professional file encryption and decryption tool written in Python, implementing AES-128 encryption using Fernet (symmetric key), SHA-256 hashing for file integrity verification, logging of all actions for auditing purposes, a professional CLI with color-coded interface, and maintains a hash record file for forensic verification.
## Features
- Generate secure encryption keys
- Encrypt and decrypt files
- Verify file integrity with SHA-256 hash
- Logs all actions in activity.log
- Tracks hashes in hash_records.txt
- Error handling for missing files, corrupted files, or wrong keys
- User-friendly CLI with clear menus and colored output
## Installation
1. Clone the repository:
git clone https://github.com/<your-username>/file-encryptor.git
cd file-encryptor
2. Create and activate a virtual environment (Windows PowerShell):
python -m venv venv
.\venv\Scripts\Activate.ps1
3. Install dependencies:
pip install -r requirements.txt
## Usage
1. Run the tool:
python main.py
2. Use the menu to:
- Generate encryption key
- Encrypt files
- Decrypt files
- Exit
3. View activity log and hash records for auditing:
notepad activity.log
notepad hash_records.txt
## Technical Details
- Encryption: Fernet (AES-128 symmetric encryption with HMAC)
- Integrity: SHA-256 hash verification
- Logging: Python logging module
- CLI: colorama for color-coded professional interface
## Example
Enter filename to encrypt: test.txt
Original File SHA-256: d2d2d2...
✔ File 'test.txt' encrypted successfully!
## Author
Shreyas R — Master’s student in Cybersecurity at RMIT University
GitHub: https://github.com/Shreyas993
