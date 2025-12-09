import os
import logging
import hashlib
from cryptography.fernet import Fernet
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

# Logging configuration
logging.basicConfig(
    filename="activity.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Function to generate a new encryption key and save it
def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
    logging.info("Generated new encryption key.")
    print(Fore.GREEN + "✔ New encryption key generated and saved as 'secret.key'")

# Function to load the key
def load_key():
    if not os.path.exists("secret.key"):
        print(Fore.RED + "✖ Error: No key found! Generate a key first (Option 1).")
        return None
    return open("secret.key", "rb").read()

# Function to calculate SHA-256 hash of a file
def calculate_hash(filename):
    sha256 = hashlib.sha256()
    with open(filename, "rb") as file:
        while chunk := file.read(4096):
            sha256.update(chunk)
    return sha256.hexdigest()

# Function to encrypt a file
def encrypt_file(filename):
    if not os.path.exists(filename):
        print(Fore.RED + "✖ Error: File not found!")
        return

    key = load_key()
    if key is None:
        return

    original_hash = calculate_hash(filename)
    print(Fore.BLUE + f"Original File SHA-256: {original_hash}")
    logging.info(f"Hash before encryption ({filename}): {original_hash}")

    f = Fernet(key)
    with open(filename, "rb") as file:
        file_data = file.read()
    encrypted_data = f.encrypt(file_data)

    encrypted_filename = filename + ".encrypted"
    with open(encrypted_filename, "wb") as file:
        file.write(encrypted_data)

    # Save hash record
    with open("hash_records.txt", "a") as record:
        record.write(f"Encrypted: {filename} | SHA-256: {original_hash}\n")

    logging.info(f"Encrypted file: {filename}")
    print(Fore.GREEN + f"✔ File '{filename}' encrypted successfully!")

# Function to decrypt a file
def decrypt_file(filename):
    if not os.path.exists(filename):
        print(Fore.RED + "✖ Error: File not found!")
        return

    key = load_key()
    if key is None:
        return

    f = Fernet(key)
    with open(filename, "rb") as file:
        encrypted_data = file.read()

    try:
        decrypted_data = f.decrypt(encrypted_data)
    except Exception:
        print(Fore.RED + "✖ Error: Wrong key or corrupted file!")
        logging.error(f"Failed to decrypt file: {filename}")
        return

    original_filename = filename.replace(".encrypted", "")
    with open(original_filename, "wb") as file:
        file.write(decrypted_data)

    decrypted_hash = calculate_hash(original_filename)
    print(Fore.BLUE + f"Decrypted File SHA-256: {decrypted_hash}")
    logging.info(f"Hash after decryption ({original_filename}): {decrypted_hash}")

    # Save hash record
    with open("hash_records.txt", "a") as record:
        record.write(f"Decrypted: {filename} | SHA-256: {decrypted_hash}\n")

    logging.info(f"Decrypted file: {filename}")
    print(Fore.GREEN + f"✔ File '{filename}' decrypted successfully!")

# Main CLI menu
def main():
    while True:
        os.system('cls')  # Clear screen at menu start
        print(Fore.CYAN + "======================================")
        print(Fore.CYAN + "   🔒 Simple File Encryption Tool 🔒 ")
        print(Fore.CYAN + "======================================")

        print(Fore.YELLOW + "\nChoose an option:")
        print(Fore.GREEN + "1. Generate Encryption Key")
        print(Fore.GREEN + "2. Encrypt a File")
        print(Fore.GREEN + "3. Decrypt a File")
        print(Fore.RED + "4. Exit")

        choice = input(Fore.YELLOW + "\nEnter your choice (1-4): ")

        if choice == "1":
            generate_key()
            input(Fore.MAGENTA + "\nPress Enter to return to menu...")

        elif choice == "2":
            filename = input(Fore.YELLOW + "Enter filename to encrypt: ")
            encrypt_file(filename)
            input(Fore.MAGENTA + "\nPress Enter to return to menu...")

        elif choice == "3":
            filename = input(Fore.YELLOW + "Enter filename to decrypt: ")
            decrypt_file(filename)
            input(Fore.MAGENTA + "\nPress Enter to return to menu...")

        elif choice == "4":
            logging.info("User exited the program.")
            print(Fore.CYAN + "Exiting... Goodbye!")
            break

        else:
            print(Fore.RED + "✖ Invalid choice. Please try again.")
            input(Fore.MAGENTA + "\nPress Enter to return to menu...")

if __name__ == "__main__":
    main()
