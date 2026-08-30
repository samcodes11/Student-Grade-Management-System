# ==========================================
#        HASHING USING SHA-256
# ==========================================

import hashlib

# Take input from the user
text = input("Enter the text to hash: ")

# Generate SHA-256 hash
hash_value = hashlib.sha256(text.encode()).hexdigest()

# Display the original text
print("\nOriginal Text:", text)

# Display the generated hash
print("SHA-256 Hash:", hash_value)