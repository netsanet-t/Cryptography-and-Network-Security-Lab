# DES constants (actual values from official DES specs)
INITIAL_PERMUTATION = [
    58, 50, 42, 34, 26, 18, 10, 2, 60, 52, 44, 36, 28, 20, 12, 4,
    62, 54, 46, 38, 30, 22, 14, 6, 64, 56, 48, 40, 32, 24, 16, 8,
    57, 49, 41, 33, 25, 17, 9, 1, 59, 51, 43, 35, 27, 19, 11, 3,
    61, 53, 45, 37, 29, 21, 13, 5, 63, 55, 47, 39, 31, 23, 15, 7
]
FINAL_PERMUTATION = [
    40, 8, 48, 16, 56, 24, 64, 32, 39, 7, 47, 15, 55, 23, 63, 31,
    38, 6, 46, 14, 54, 22, 62, 30, 37, 5, 45, 13, 53, 21, 61, 29,
    36, 4, 44, 12, 52, 20, 60, 28, 35, 3, 43, 11, 51, 19, 59, 27,
    34, 2, 42, 10, 50, 18, 58, 26, 33, 1, 41, 9, 49, 17, 57, 25
]
EXPANSION_TABLE = [
    32, 1, 2, 3, 4, 5, 4, 5, 6, 7, 8, 9, 8, 9, 10, 11,
    12, 13, 12, 13, 14, 15, 16, 17, 16, 17, 18, 19, 20, 21, 20, 21,
    22, 23, 24, 25, 24, 25, 26, 27, 28, 29, 28, 29, 30, 31, 32, 1
]
S_BOXES = [
    # S1
    [
        [14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
        [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
        [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0],
        [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13]
    ],
    # S2
    [
        [15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10],
        [3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5],
        [0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15],
        [13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9]
    ],
    # S3
    [
        [10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8],
        [13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1],
        [13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7],
        [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12]
    ],
    # S4
    [
        [7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15],
        [13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9],
        [10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4],
        [3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14]
    ],
    # S5
    [
        [2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9],
        [14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6],
        [4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14],
        [11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3]
    ],
    # S6
    [
        [12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11],
        [10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8],
        [9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6],
        [4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13]
    ],
    # S7
    [
        [4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1],
        [13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6],
        [1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2],
        [6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12]
    ],
    # S8
    [
        [13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7],
        [1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2],
        [7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8],
        [2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11]
    ]
]
P_BOX = [
    16, 7, 20, 21, 29, 12, 28, 17, 1, 15, 23, 26, 5, 18, 31, 10,
    2, 8, 24, 14, 32, 27, 3, 9, 19, 13, 30, 6, 22, 11, 4, 25
]
PC1 = [
    57, 49, 41, 33, 25, 17, 9, 1, 58, 50, 42, 34, 26, 18,
    10, 2, 59, 51, 43, 35, 27, 19, 11, 3, 60, 52, 44, 36,
    63, 55, 47, 39, 31, 23, 15, 7, 62, 54, 46, 38, 30, 22,
    14, 6, 61, 53, 45, 37, 29, 21, 13, 5, 28, 20, 12, 4
]
PC2 = [
    14, 17, 11, 24, 1, 5, 3, 28, 15, 6, 21, 10, 23, 19, 12, 4,
    26, 8, 16, 7, 27, 20, 13, 2, 41, 52, 31, 37, 47, 55, 30, 40,
    51, 45, 33, 48, 44, 49, 39, 56, 34, 53, 46, 42, 50, 36, 29, 32
]
SHIFT_SCHEDULE = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]

def permute(block, table):
    # Adjust for 0-based indexing since DES tables are 1-based
    return [block[i - 1] for i in table]

def xor(bits1, bits2):
    return [b1 ^ b2 for b1, b2 in zip(bits1, bits2)]

def sbox_substitution(bits):
    result = []
    for i in range(8):
        chunk = bits[i*6:(i+1)*6]
        # First and last bits form the row
        row = int(f"{chunk[0]}{chunk[5]}", 2)
        # Middle four bits form the column
        col = int("".join(str(x) for x in chunk[1:5]), 2)
        val = S_BOXES[i][row][col]
        # Convert the 4-bit S-box output to a list of integers
        result.extend([int(b) for b in f"{val:04b}"])
    return result

def generate_keys(key):
    # Initial permutation of the 64-bit key (PC1 reduces it to 56 bits)
    key = permute(key, PC1)
    # Split into two 28-bit halves
    left, right = key[:28], key[28:]
    keys = []
    for shift in SHIFT_SCHEDULE:
        # Perform circular left shifts on both halves
        left = left[shift:] + left[:shift]
        right = right[shift:] + right[:shift]
        # Combine and permute to get the 48-bit round key (PC2)
        combined = left + right
        keys.append(permute(combined, PC2))
    return keys

def des_round(left, right, round_key):
    # Expansion P-box on the right half (32 bits -> 48 bits)
    expanded_right = permute(right, EXPANSION_TABLE)
    # XOR with the 48-bit round key
    xored = xor(expanded_right, round_key)
    # S-box substitution (48 bits -> 32 bits)
    sboxed = sbox_substitution(xored)
    # Permutation P-box on the S-box output
    permuted = permute(sboxed, P_BOX)
    # XOR the result with the left half
    new_right = xor(left, permuted)
    # The new left half is the original right half
    return right, new_right

def des_encrypt_block(block, keys):
    # Initial Permutation of the 64-bit plaintext block
    block = permute(block, INITIAL_PERMUTATION)
    # Split into 32-bit left and right halves
    left, right = block[:32], block[32:]
    # 16 rounds of DES
    for round_key in keys:
        left, right = des_round(left, right, round_key)
    # After 16 rounds, swap the final left and right halves
    combined = right + left
    # Final Permutation
    return permute(combined, FINAL_PERMUTATION)

def des_decrypt_block(block, keys):
    # Decryption is the same as encryption, but with round keys in reverse order
    return des_encrypt_block(block, keys[::-1])

def str_to_bits(s):
    # Converts a string to a list of binary integers (e.g., 'A' -> [0,1,0,0,0,0,0,1])
    return [int(b) for char in s for b in f"{ord(char):08b}"]

def bits_to_str(bits):
    # Converts a list of binary integers back to a string
    chars = [chr(int("".join(str(b) for b in bits[i:i+8]), 2)) for i in range(0, len(bits), 8)]
    return "".join(chars)

def binary_to_bits(binary_string):
    """Converts a binary string to a list of binary integers."""
    return [int(b) for b in binary_string]

def bits_to_binary(bits):
    """Converts a list of binary integers to a binary string."""
    return "".join(str(b) for b in bits)


# --- Main interactive menu ---
if __name__ == "__main__":
    print("--- DES Encryption/Decryption Tool ---")

    while True:
        print("\nChoose an option:")
        print("1. Encrypt Plaintext")
        print("2. Decrypt Ciphertext")
        print("3. Exit")

        choice = input("Enter your choice (1, 2, or 3): ").strip()

        if choice == '1': # Encryption
            print("\n--- Encryption Mode ---")
            while True:
                plaintext_input = input("Enter plaintext (exactly 8 characters for a single block): ")
                if len(plaintext_input) == 8:
                    break
                else:
                    print("Plaintext must be exactly 8 characters long. Please try again.")

            while True:
                key_input = input("Enter 8-character key: ")
                if len(key_input) == 8:
                    break
                else:
                    print("Key must be exactly 8 characters long. Please try again.")

            print(f"\nOriginal Plaintext: {plaintext_input}")
            print(f"Key: {key_input}")

            plaintext_bits = str_to_bits(plaintext_input)
            key_bits = str_to_bits(key_input)
            keys = generate_keys(key_bits)

            encrypted_bits = des_encrypt_block(plaintext_bits, keys)
            encrypted_binary_string = bits_to_binary(encrypted_bits) # Convert to binary string for output

            print(f"Encrypted Ciphertext (Binary): {encrypted_binary_string}")

        elif choice == '2': # Decryption
            print("\n--- Decryption Mode ---")
            while True:
                # For decryption, expect a 64-bit binary string
                ciphertext_binary_input = input("Enter ciphertext (exactly 64 binary digits, 0s and 1s): ").strip()
                if len(ciphertext_binary_input) == 64 and all(c in '01' for c in ciphertext_binary_input):
                    break
                else:
                    print("Ciphertext must be exactly 64 binary digits (0s and 1s). Please try again.")

            while True:
                key_input = input("Enter 8-character key: ")
                if len(key_input) == 8:
                    break
                else:
                    print("Key must be exactly 8 characters long. Please try again.")

            print(f"\nCiphertext (Binary): {ciphertext_binary_input}")
            print(f"Key: {key_input}")

            # Convert binary ciphertext string to bits
            ciphertext_bits = binary_to_bits(ciphertext_binary_input)
            key_bits = str_to_bits(key_input)
            keys = generate_keys(key_bits)

            decrypted_bits = des_decrypt_block(ciphertext_bits, keys)
            decrypted_text = bits_to_str(decrypted_bits)

            print(f"Decrypted Plaintext: {decrypted_text}")

        elif choice == '3': # Exit
            print("Exiting DES tool. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")