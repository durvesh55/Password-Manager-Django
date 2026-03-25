from cryptography.fernet import Fernet

# Generate once and keep it
key = Fernet.generate_key()
cipher = Fernet(key)

def encrypt_password(password):
    return cipher.encrypt(password.encode()).decode()

def decrypt_password(password):
    return cipher.decrypt(password.encode()).decode()