import hashlib

def calculate_hash(block):
    block_copy = block.copy()
    del block_copy["hash"]
    sha256 = hashlib.sha256(str(block_copy).encode())
    hash_op = sha256.hexdigest()
    return hash_op 

def add_block(data):
    previous_block = blockchain[-1]
    new_block = {
        "block_number" : previous_block["block_number"] + 1 , 
        "data" : data ,
        "PH" : previous_block["hash"],
        "hash" : ""


    }
    new_block["hash"] =  calculate_hash(new_block) 
    blockchain.append(new_block)
    return new_block


def validate_chain():
    for i in range(1, len(blockchain)):
        current_block = blockchain[i]
        previous_block = blockchain[i - 1]

        if current_block["PH"] != previous_block["hash"] or calculate_hash(current_block) != current_block["hash"] :
            return "tampered"
    return "Nothing has been tampered"


genesis_block = {
    "block_number" : 0,
    "data" : "hello", 
    "PH" : 0 , 
    "hash" : ""
}

genesis_block["hash"] = calculate_hash(genesis_block)
blockchain = [genesis_block]

add_block("Blah Blah Blah")
add_block("A B C D E F")

for blocks in blockchain:
    print(blocks["data"] ,  ":", blocks["hash"])

   
   
print("Original chain:", validate_chain())

blockchain[1]["data"] = "changed"

print("After modification:", validate_chain())