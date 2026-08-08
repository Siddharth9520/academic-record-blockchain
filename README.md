# 🎓 Academic Record Blockchain

A simple Python-based blockchain application for storing, displaying, and verifying academic records using blockchain concepts and SHA-256 hashing.

---

## 📌 Project Overview

The **Academic Record Blockchain** is an educational project that demonstrates how blockchain technology can be used to maintain the integrity of academic records.

Each academic record is stored inside a blockchain block. Every block contains a unique cryptographic hash and the hash of the previous block, creating a secure chain of blocks.

If the data of any block is modified, its hash changes and the blockchain verification system can detect the modification.

---

## 🎯 Objectives

The main objectives of this project are:

- Understand the basic concept of blockchain technology.
- Store academic records in blockchain blocks.
- Generate unique SHA-256 hashes for blocks.
- Link each block with the previous block.
- Verify the integrity of the blockchain.
- Demonstrate data tampering detection.
- Implement blockchain concepts using Python classes and objects.
- Create an interactive command-line interface.

---

## 🚀 Features

### 1. Add Academic Record

Users can enter:

- Student Name
- University Name
- Degree
- Graduation Year
- Student ID

The academic record is then stored as a new block in the blockchain.

### 2. Print Blockchain

Displays all blocks in the blockchain along with:

- Block Index
- Student Data
- Block Hash
- Previous Hash
- Timestamp

### 3. Verify Blockchain

Checks:

- Whether the current block's hash is valid.
- Whether the previous hash matches the previous block.
- Whether the blockchain has been tampered with.

If everything is correct:

```text
✅ Blockchain is valid!

If a block has been modified:

❌ Hash mismatch at block X
4. Exit

Closes the command-line application.

🧱 Blockchain Structure

Each block contains the following information:

Block
│
├── Index
├── Previous Hash
├── Timestamp
├── Data
└── Hash

The academic record stored in the block contains:

Student Name
University
Degree
Graduation Year
Student ID
🔐 How Blockchain Works in This Project

The blockchain starts with a Genesis Block.

Genesis Block
     │
     ▼
Academic Record Block 1
     │
     ▼
Academic Record Block 2
     │
     ▼
Academic Record Block 3

Each block stores the hash of the previous block.

For example:

Block 0
Previous Hash: 0
Hash: ABC123
       │
       ▼
Block 1
Previous Hash: ABC123
Hash: DEF456
       │
       ▼
Block 2
Previous Hash: DEF456
Hash: XYZ789

This connection makes the blockchain resistant to unnoticed data modification.

🔑 SHA-256 Hashing

This project uses the SHA-256 cryptographic hashing algorithm provided by Python's hashlib library.

The block hash is generated using:

hashlib.sha256(block_string.encode('utf-8')).hexdigest()

The hash is calculated from:

Block index
Previous block hash
Timestamp
Block data

Even a small change in the block data produces a completely different hash.

🧠 Technologies Used
Technology	Purpose
Python	Main programming language
hashlib	SHA-256 hashing
JSON	Data serialization
time	Timestamp generation
Git	Version control
GitHub	Source code hosting
📂 Project Structure
academic-record-blockchain/
│
├── academic_record_authentication.py
├── README.md
└── .gitignore
💻 Program Menu

When the program starts, the following menu is displayed:

--- Academic Record Blockchain ---

1. Add Academic Record
2. Print Blockchain
3. Verify Blockchain
4. Exit

Enter your choice:
▶️ How to Run the Project
Step 1: Clone the Repository
git clone https://github.com/Siddharth9520/academic-record-blockchain.git
Step 2: Open the Project
cd academic-record-blockchain
Step 3: Run the Python Program
python academic_record_authentication.py
🧪 Example Usage
Add an Academic Record
Enter your choice: 1

Enter student name: Siddharth Kumbhar
Enter university name: MIT Academy of Engineering
Enter degree: B.Tech CSE AI & ML
Enter graduation year: 2029
Enter student ID: MIT2026AIML01

Output:

✅ Record added for Siddharth Kumbhar!
Print Blockchain

Select:

Enter your choice: 2

Example output:

-----------------------------
Block Index     : 0
Student Data    : Genesis Block
Block Hash      : 8f3a...
Previous Hash   : 0
Timestamp       : Sun Aug 9 01:15:20 2026

-----------------------------
Block Index     : 1
Student Data    : {
    'student_name': 'Siddharth Kumbhar',
    'university': 'MIT Academy of Engineering',
    'degree': 'B.Tech CSE AI & ML',
    'graduation_year': '2029',
    'student_id': 'MIT2026AIML01'
}
Block Hash      : a92c...
Previous Hash   : 8f3a...
Timestamp       : Sun Aug 9 01:15:30 2026
Verify Blockchain

Select:

Enter your choice: 3

Output:

✅ Blockchain is valid!
🛡️ Tampering Detection

The blockchain verifies two important conditions for every block.

Hash Verification

The program recalculates the current block's hash:

if current.hash != current.calculate_hash():

If the stored hash and calculated hash are different, the block has been modified.

Previous Hash Verification

The program also checks:

if current.previous_hash != previous.hash:

This ensures that every block is correctly connected to the previous block.

🔄 Blockchain Verification Process
Start
  │
  ▼
Read Blockchain
  │
  ▼
Check Current Block Hash
  │
  ├── Invalid ──► ❌ Hash Mismatch
  │
  ▼
Check Previous Block Hash
  │
  ├── Invalid ──► ❌ Previous Hash Mismatch
  │
  ▼
Check Next Block
  │
  ▼
All Blocks Valid
  │
  ▼
✅ Blockchain is Valid
🏗️ Main Python Classes
Block

The Block class represents an individual blockchain block.

It stores:

index
previous_hash
timestamp
data
hash
Blockchain

The Blockchain class manages the complete chain.

It provides methods for:

create_genesis_block()
add_block()
verify_blockchain()
print_chain()
📚 Concepts Demonstrated

This project demonstrates several important programming and computer science concepts:

Object-Oriented Programming
Python Classes
Constructors
Functions
Dictionaries
Lists
Loops
Conditional Statements
User Input
SHA-256 Hashing
JSON Serialization
Timestamps
Blockchain Structure
Data Integrity
Tamper Detection
Git and GitHub
⚠️ Important Note

This project is designed for educational and demonstration purposes.

It is a simplified blockchain implementation and should not be used as a production system for storing real academic records.

A real-world academic credential platform would require additional security mechanisms such as:

Digital signatures
Authentication and authorization
Encryption
Decentralized storage
Database integration
Smart contracts
Access control
Privacy protection
Secure identity management
🔮 Future Improvements

Possible improvements include:

 Add a graphical user interface.
 Add student login and authentication.
 Add administrator login.
 Store blockchain data permanently.
 Add digital signatures.
 Add encryption.
 Add database integration.
 Add QR-code verification.
 Generate digital academic certificates.
 Add certificate verification using a unique ID.
 Implement smart contracts.
 Deploy the system on a real blockchain network.
 Add REST API support.
 Add web-based certificate verification.
👨‍💻 Author

Siddharth Kumbhar

B.Tech – Computer Science Engineering
Artificial Intelligence & Machine Learning

⭐ Project Purpose

This project was developed to understand the fundamental concepts of Blockchain, Cryptographic Hashing, Data Integrity, and Python Object-Oriented Programming through a practical academic record management application.
