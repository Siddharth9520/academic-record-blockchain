import hashlib
import time
import json

# Block class to represent an academic record block
class Block:
    def __init__(self, index, previous_hash, timestamp, data):
        self.index = index
        self.previous_hash = previous_hash
        self.timestamp = timestamp
        self.data = data
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = f"{self.index}{self.previous_hash}{self.timestamp}{json.dumps(self.data, sort_keys=True)}"
        return hashlib.sha256(block_string.encode('utf-8')).hexdigest()

    def __repr__(self):
        return (
            f"Block(Index: {self.index}, Hash: {self.hash[:10]}..., "
            f"Previous Hash: {self.previous_hash[:10]}..., Timestamp: {time.ctime(self.timestamp)})"
        )


# Blockchain class to manage chain of blocks
class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, "0", time.time(), "Genesis Block")

    def add_block(self, data):
        last_block = self.chain[-1]
        new_block = Block(len(self.chain), last_block.hash, time.time(), data)
        self.chain.append(new_block)

    def verify_blockchain(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.hash != current.calculate_hash():
                print(f"❌ Hash mismatch at block {i}")
                return False
            if current.previous_hash != previous.hash:
                print(f"❌ Previous hash mismatch at block {i}")
                return False
        print("✅ Blockchain is valid!")
        return True

    def print_chain(self):
        for block in self.chain:
            print("\n-----------------------------")
            print(f"Block Index     : {block.index}")
            print(f"Student Data    : {block.data}")
            print(f"Block Hash      : {block.hash}")
            print(f"Previous Hash   : {block.previous_hash}")
            print(f"Timestamp       : {time.ctime(block.timestamp)}")
        print("\n✔️ End of Chain\n")


# Function to add academic records to the blockchain
def add_academic_record(blockchain, student_name, university, degree, graduation_year, student_id):
    academic_record = {
        "student_name": student_name,
        "university": university,
        "degree": degree,
        "graduation_year": graduation_year,
        "student_id": student_id
    }
    blockchain.add_block(academic_record)
    print(f"✅ Record added for {student_name}!")


# Main program (CLI)
def main():
    blockchain = Blockchain()

    while True:
        print("\n--- Academic Record Blockchain ---")
        print("1. Add Academic Record")
        print("2. Print Blockchain")
        print("3. Verify Blockchain")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            student_name = input("Enter student name: ")
            university = input("Enter university name: ")
            degree = input("Enter degree: ")
            graduation_year = input("Enter graduation year: ")
            student_id = input("Enter student ID: ")
            add_academic_record(blockchain, student_name, university, degree, graduation_year, student_id)

        elif choice == '2':
            blockchain.print_chain()

        elif choice == '3':
            blockchain.verify_blockchain()

        elif choice == '4':
            print("Exiting...")
            break

        else:
            print("❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()