# Cryptography and Network Security - Lab-1 Programming Assignment
# Implements Caesar Cipher and Playfair Cipher with encryption and decryption

def caesar_cipher():
    """Implements the Caesar Cipher for encryption and decryption."""
    # Prompt user to choose encryption or decryption
    action = input("What would you like to do? Enter E for Encryption or D for Decryption: ").upper()
    if action not in ['E', 'D']:
        print("Invalid choice. Please enter E or D.")
        return

    # Read the text to process
    text = input("Enter the plain text or cipher text: ")

    # Read and validate the key
    try:
        key = int(input("Enter the key value (0-25): "))
        if not 0 <= key <= 25:
            raise ValueError
    except ValueError:
        print("Invalid key. It must be an integer between 0 and 25.")
        return

    # Process the text character by character
    result = ""
    for char in text:
        if char.isspace():
            # Preserve spaces as per requirements
            result += char
        elif char.isalpha():
            # Determine the base ASCII value based on case
            base = 65 if char.isupper() else 97
            # Convert letter to number (0-25)
            num = ord(char) - base
            # Apply shift based on action
            if action == 'E':
                new_num = (num + key) % 26  # Shift right for encryption
            else:
                new_num = (num - key) % 26  # Shift left for decryption
            # Convert back to letter
            result += chr(new_num + base)
        else:
            # Handle invalid characters
            print("Error: Only letters and spaces are allowed.")
            return

    # Display the result
    print("Result:", result)

def generate_playfair_matrix(keyword):
    """Generates a 5x5 matrix for the Playfair Cipher based on the keyword."""
    # Convert keyword to uppercase and replace 'J' with 'I'
    keyword = keyword.upper().replace('J', 'I')
    # Remove duplicates while preserving order
    seen = set()
    matrix_letters = []
    for char in keyword:
        if char.isalpha() and char not in seen:
            seen.add(char)
            matrix_letters.append(char)
    
    # Fill remaining letters (A-Z, excluding J)
    alphabet = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'
    for char in alphabet:
        if char not in seen:
            matrix_letters.append(char)
    
    # Create 5x5 matrix
    matrix = [matrix_letters[i:i+5] for i in range(0, 25, 5)]
    return matrix

def process_playfair_text(text, action):
    """Processes text into pairs for Playfair Cipher."""
    # Convert to uppercase, replace 'J' with 'I', remove non-letters
    text = ''.join(char.upper() for char in text if char.isalpha())
    
    if action == 'D':
        # For decryption, split into pairs directly
        if len(text) % 2 != 0:
            print("Error: Ciphertext must have even length.")
            return None
        return [text[i:i+2] for i in range(0, len(text), 2)]
    else:
        # For encryption, form pairs with 'X' insertion
        pairs = []
        i = 0
        while i < len(text):
            if i == len(text) - 1:
                # If odd length, add 'X'
                pairs.append(text[i] + 'X')
                break
            elif text[i] == text[i + 1]:
                # If same letters, insert 'X'
                pairs.append(text[i] + 'X')
                i += 1
            else:
                # Normal pair
                pairs.append(text[i] + text[i + 1])
                i += 2
        return pairs

def playfair_encrypt(pair, matrix, pos):
    """Encrypts a pair of letters using Playfair Cipher rules."""
    a, b = pair
    row_a, col_a = pos[a]
    row_b, col_b = pos[b]
    
    if row_a == row_b:
        # Same row: shift right
        return matrix[row_a][(col_a + 1) % 5] + matrix[row_b][(col_b + 1) % 5]
    elif col_a == col_b:
        # Same column: shift down
        return matrix[(row_a + 1) % 5][col_a] + matrix[(row_b + 1) % 5][col_b]
    else:
        # Rectangle: swap corners
        return matrix[row_a][col_b] + matrix[row_b][col_a]

def playfair_decrypt(pair, matrix, pos):
    """Decrypts a pair of letters using Playfair Cipher rules."""
    a, b = pair
    row_a, col_a = pos[a]
    row_b, col_b = pos[b]
    
    if row_a == row_b:
        # Same row: shift left
        return matrix[row_a][(col_a - 1) % 5] + matrix[row_b][(col_b - 1) % 5]
    elif col_a == col_b:
        # Same column: shift up
        return matrix[(row_a - 1) % 5][col_a] + matrix[(row_b - 1) % 5][col_b]
    else:
        # Rectangle: swap corners (same as encryption)
        return matrix[row_a][col_b] + matrix[row_b][col_a]

def playfair_cipher():
    """Implements the Playfair Cipher for encryption and decryption."""
    # Prompt user to choose encryption or decryption
    action = input("What would you like to do? Enter E for Encryption or D for Decryption: ").upper()
    if action not in ['E', 'D']:
        print("Invalid choice. Please enter E or D.")
        return

    # Read text and keyword
    text = input("Enter the plain text or cipher text: ")
    keyword = input("Enter the keyword: ")

    # Generate matrix and position dictionary
    matrix = generate_playfair_matrix(keyword)
    pos = {matrix[i][j]: (i, j) for i in range(5) for j in range(5)}

    # Process text into pairs
    pairs = process_playfair_text(text, action)
    if pairs is None:
        return

    # Encrypt or decrypt each pair
    result = ""
    for pair in pairs:
        if action == 'E':
            result += playfair_encrypt(pair, matrix, pos)
        else:
            result += playfair_decrypt(pair, matrix, pos)

    # Display the result
    print("Result:", result)

def main():
    """Main function to select and run the desired cipher."""
    print("Cryptography and Network Security - Lab-1")
    print("Choose cipher:")
    print("1. Caesar Cipher")
    print("2. Playfair Cipher")
    choice = input("Enter 1 or 2: ")
    
    if choice == '1':
        caesar_cipher()
    elif choice == '2':
        playfair_cipher()
    else:
        print("Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    main()