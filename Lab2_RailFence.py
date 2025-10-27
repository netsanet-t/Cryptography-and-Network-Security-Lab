# Cryptography and Network Security - Lab-2 Programming Assignment
# Implements Rail Fence Cipher for encryption and decryption

def rail_fence_encrypt(plain_text, depth, times):
    """Encrypts the plain text using Rail Fence Cipher with given depth and repetitions."""
    # Repeat the encryption process 'times' times
    for _ in range(times):
        # Initialize the rail fence matrix with empty strings
        rail = [''] * depth
        direction = 1  # 1 for down, -1 for up
        row = 0

        for char in plain_text:
            rail[row] += char
            row += direction
            if row == depth:
                row = depth - 2
                direction = -1
            elif row == -1:
                row = 1
                direction = 1

        # Read off the rows to get the cipher text
        plain_text = ''.join(rail)

    return plain_text

def rail_fence_decrypt(cipher_text, depth, times):
    """Decrypts the cipher text using Rail Fence Cipher with given depth and repetitions."""
    # Since decryption is the reverse of encryption, we can use the same function
    # but we need to repeat the process 'times' times
    for _ in range(times):
        # Calculate the length of the text
        n = len(cipher_text)
        # Initialize the rail fence matrix with placeholders
        rail = [['' for _ in range(n)] for _ in range(depth)]
        # Track the position in each rail
        rail_pos = [0] * depth
        direction = 1  # 1 for down, -1 for up
        row = 0

        # Mark the positions in the rail fence
        for i in range(n):
            rail[row][rail_pos[row]] = '*'
            rail_pos[row] += 1
            row += direction
            if row == depth:
                row = depth - 2
                direction = -1
            elif row == -1:
                row = 1
                direction = 1

        # Fill the rail fence with cipher text characters
        index = 0
        for r in range(depth):
            for c in range(rail_pos[r]):
                rail[r][c] = cipher_text[index]
                index += 1

        # Read the rail fence in a zigzag pattern to get the plain text
        plain_text = ''
        row = 0
        direction = 1
        for _ in range(n):
            plain_text += rail[row].pop(0)
            row += direction
            if row == depth:
                row = depth - 2
                direction = -1
            elif row == -1:
                row = 1
                direction = 1

        cipher_text = plain_text

    return plain_text

def main():
    """Main function to run the Rail Fence Cipher program."""
    print("Cryptography and Network Security - Lab-2")
    print("Rail Fence Cipher Implementation")
    
    # Prompt user to choose encryption or decryption
    action = input("What would you like to do? Enter E for Encryption or D for Decryption: ").upper()
    if action not in ['E', 'D']:
        print("Invalid choice. Please enter E or D.")
        return

    # Read the text to process
    text = input("Enter the plain text or cipher text: ")

    # Read the key values
    try:
        depth = int(input("Enter the depth (d): "))
        times = int(input("Enter the number of times (t): "))
        if depth < 1 or times < 1:
            raise ValueError
    except ValueError:
        print("Invalid input. Depth and times must be positive integers.")
        return

    # Perform encryption or decryption
    if action == 'E':
        result = rail_fence_encrypt(text, depth, times)
    else:
        result = rail_fence_decrypt(text, depth, times)

    # Display the result
    print("Result:", result)

if __name__ == "__main__":
    main()