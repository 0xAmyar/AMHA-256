from amha256 import amha256

messages = [
    "Hello, World!",
    "AMHA-256",
    "Open Source"
]

for message in messages:
    print(f"Input: {message}")
    print(f"Hash:  {amha256(message)}")
    print("-" * 50)
