# VPN Confidentiality Demonstration

def encrypt(data, key):
    return bytes([data[i] ^ key[i % len(key)]
                  for i in range(len(data))])

message = input("Enter the message: ")
key = input("Enter shared key: ")

data = message.encode()
secret_key = key.encode()

encrypted = encrypt(data, secret_key)

print("\nOriginal Message:", message)
print("Captured Data:", encrypted)

decrypted = encrypt(encrypted, secret_key)

print("Decrypted Message:", decrypted.decode())
