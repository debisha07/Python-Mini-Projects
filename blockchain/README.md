# Basic Blockchain Implementation in Python

A beginner-friendly implementation of a basic blockchain using Python and SHA-256 hashing. This project demonstrates how blocks are created, linked together, and validated to detect unauthorised modifications.

## Features

- **Genesis Block:** Creates the first block in the blockchain.
- **SHA-256 Hashing:** Generates a unique hash for each block using Python's `hashlib` module.
- **Block Creation:** Allows new blocks to be added dynamically.
- **Hash Linking:** Each block stores the hash of the previous block.
- **Chain Validation:** Checks whether the stored hashes and previous-hash references are consistent.
- **Tampering Detection:** Detects changes made to existing block data.

## How It Works

Each block contains four main fields:

| Field | Description |
|---|---|
| Block Number | Position of the block in the chain |
| Data | Information stored inside the block |
| Previous Hash (PH) | Hash of the preceding block |
| Hash | SHA-256 hash of the current block |

Every block is connected to the previous block through its hash.

If someone modifies the data inside a block, its recalculated hash will differ from the stored hash. This causes the blockchain validation process to detect the modification.

## Technologies Used

- Python 3
- `hashlib` (SHA-256)

No external Python libraries are required.

## How to Run

1. Clone this repository.
2. Navigate to the blockchain project directory.
3. Run the Python file:

```bash
python3 blockchain.py
```
