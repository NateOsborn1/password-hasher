import hashlib
import json
from datetime import datetime

# File to store log data (Account, version, date created)
LOG_FILE = "log.txt"

# Load existing log data from the file
def load_log():
    try:
        with open(LOG_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

# Save updated log data to the file
def save_log(log_data):
    with open(LOG_FILE, "w") as file:
        json.dump(log_data, file, indent=4)

# Generate a hashed password with version number included
def generate_hashed_password(account, password, salt, version):
    data = f"{account}{password}{salt}{version}"
    return "O!" + hashlib.sha256(data.encode()).hexdigest()

# Main function to handle the password operations
def main():
    log_data = load_log()

    while True:
        print("\nOptions:")
        print("1. Generate hashed password")
        print("2. Update password version for a website/account")
        print("3. View log file")
        print("4. Regenerate old password")
        print("5. Exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            # Generate a hashed password
            account = input("Enter the website: ").strip()
            password = input("Enter your account name: ")
            salt = input("Enter your salt: ")
            version = log_data.get(account, {}).get("version", 1)
            hashed_password = generate_hashed_password(account, password, salt, version)
            print(f"Generated hashed password: {hashed_password}")

        elif choice == "2":
            # Update password version
            account = input("Enter the website: ").strip()
            if account not in log_data:
                log_data[account] = {"version": 1, "updated_at": str(datetime.now())}
                print(f"Account '{account}' added with version 1.")
            else:
                log_data[account]["version"] += 1
                log_data[account]["updated_at"] = str(datetime.now())
                print(f"Account '{account}' updated to version {log_data[account]['version']}.")

            save_log(log_data)

        elif choice == "3":
            # View log file
            print("\nCurrent Log:")
            for account, info in log_data.items():
                print(f"{account}: Version {info['version']}, Last Updated: {info['updated_at']}")

        elif choice == "4":
            # Regenerate old password
            #need to take an input of salt, password, and version
            account = input("Enter your website: ")
            password = input("Enter your account name: ")
            salt = input("Enter the salt: ").strip()
            version = input("Enter the version number: ")
            hashed_password = generate_hashed_password(account, password, salt, version)
            print(f"Generated hashed password: {hashed_password}")


        elif choice == "5":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
