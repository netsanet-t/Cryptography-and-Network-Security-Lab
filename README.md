# 🔐 Cryptography and Network Security Lab Programs

This repository contains Python implementations of classic cryptographic algorithms developed as part of a **Cryptography and Network Security laboratory course**.  
Each program demonstrates how encryption and decryption work in different cipher models — from simple substitution to modern block encryption.

---

## 📂 Repository Structure
```bash
Cryptography-and-Network-Security-Lab/
│
├── Lab1_Caesar_Playfair.py # Implements Caesar Cipher and Playfair Cipher
├── Lab2_RailFence.py # Implements Rail Fence Cipher
├── Lab3_DES.py # Implements DES Algorithm
└── README.md
```
---

## 🧠 Overview of Programs

### 🧩 Lab 1 — Caesar & Playfair Cipher

**File:** `Lab1_Caesar_Playfair.py`  

Implements two classical encryption algorithms:

- **Caesar Cipher:** A simple substitution cipher that shifts each letter by a fixed number of positions.
- **Playfair Cipher:** A digraph substitution cipher that encrypts pairs of letters using a 5x5 matrix.

**Features:**

- Supports both encryption and decryption.
- Input validation for text and key.
- Preserves spacing and handles duplicate letters in Playfair Cipher.

---

### 🧩 Lab 2 — Rail Fence Cipher

**File:** `Lab2_RailFence.py`  

Implements the **Rail Fence Cipher**, a transposition cipher that arranges text in a zigzag pattern across multiple rails.

**Features:**

- Encryption and decryption modes.
- Adjustable rail depth (`d`) and number of repetitions (`t`).
- Demonstrates how transposition changes data positions without altering characters.

---

### 🧩 Lab 3 — Data Encryption Standard (DES)

**File:** `Lab3_DES.py`  

Implements the **DES algorithm**, a symmetric-key block cipher operating on 64-bit blocks.

**Features:**

- Full bit-level implementation of DES components:
  - Initial and Final Permutations
  - Key generation using PC-1, PC-2, and Shift Schedule
  - Expansion, S-Boxes, and P-Box operations
- Command-line interface for encryption and decryption.
- Accepts 8-character plaintext and key for single-block operation.

---

## 🧰 How to Run

1. Make sure you have **Python 3** installed.
2. Run a program:

```bash
python Lab1_Caesar_Playfair.py
Follow the on-screen menu prompts to choose encryption or decryption, enter text, and provide the key.
```

🧑‍🏫 Educational Use
These programs are designed for learning and demonstration of classical and modern cryptographic concepts in:

- Cryptography and Network Security courses
- Computer Science assignments
- Cybersecurity practice labs

They provide a clear understanding of how plaintext is transformed into ciphertext using different encryption models.

## Author
Netsanet Teklegiorgis Brhane,
Computer Science and Engineering Department
