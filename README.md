# 🔒 File Encryptor Tool
A command-line tool, written in Python, for encrypting and decrypting files. It encrypts with Fernet (AES-128 in CBC mode with an HMAC-SHA256 tag), records a SHA-256 hash of each file so integrity can be checked later, and writes every action to a log.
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
git clone https://github.com/Shreyas993/file-encryptor.git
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
Shreyas Ramkumar – Master of Cyber Security graduate, RMIT University
GitHub: https://github.com/Shreyas993
