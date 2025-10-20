"""
Auther: Danielle Lieberman
Program name: end python
Description: encrypts and decrypts messages + displays the program arguments
Date: 13-10-25
"""
import sys
import os
import logging

LOG_DIR = "log"
LOG_FILE = os.path.join(LOG_DIR, "program.log")

# create folder if it doesn't exist
if not os.path.isdir(LOG_DIR):
    os.makedirs(LOG_DIR)

# Configure logging: save all messages to a file
logging.basicConfig(
    level=logging.INFO,
    format = '%(asctime)s - %(levelname)s - %(message)s',
    filename = LOG_FILE,
    filemode = "a"
)

#constants
FILE_NAME = "encrypted_message.txt"

CYPHER_TABLE = {
    "A": 56,
    "B": 57,
    "C": 58,
    "D": 59,
    "E": 40,
    "F": 41,
    "G": 42,
    "H": 43,
    "I": 44,
    "J": 45,
    "K": 46,
    "L": 47,
    "M": 48,
    "N": 49,
    "O": 60,
    "P": 61,
    "Q": 62,
    "R": 63,
    "S": 64,
    "T": 65,
    "U": 66,
    "V": 67,
    "W": 68,
    "X": 69,
    "Y": 10,
    "Z": 11,
    "a": 12,
    "b": 13,
    "c": 14,
    "d": 15,
    "e": 16,
    "f": 17,
    "g": 18,
    "h": 19,
    "i": 30,
    "j": 31,
    "k": 32,
    "l": 33,
    "m": 34,
    "n": 35,
    "o": 36,
    "p": 37,
    "q": 38,
    "r": 39,
    "s": 90,
    "t": 91,
    "u": 92,
    "v": 93,
    "w": 94,
    "x": 95,
    "y": 96,
    "z": 97,
    " ": 98,
    ",": 99,
    ".": 100,
    "'": 101,
    "!": 102,
    "-": 103
}

REVERSED_CYPHER_TABLE = {value: key for key, value in CYPHER_TABLE.items()}

# functions
def encrypt():
    """
    The function asks the user to enter a message and then encrypts it and
    saves it in a file
    return: encrypted message
    """
    message = input("Enter message to encrypt: ")
    logging.info(f"User entered message to encrypt: {message}")

    # The message is being encrypted.
    msg = ",".join(str(CYPHER_TABLE[key]) for key in message)

    # saving in a file
    with open(FILE_NAME, "w") as f:
        f.write(msg)

    logging.info("Message encrypted and saved to file.")
    logging.info(f"Encrypted message: {msg}")
    return msg



def decrypt():
    """
    The function takes the encrypted file and decrypts it
    return: decrypted message
    """
    #checking if the file exists
    if not os.path.exists(FILE_NAME):
        logging.error("The file does not exist.")
        print("Error: The file does not exist")
        sys.exit(1)
    #making sure the file isn't empty
    if os.path.getsize(FILE_NAME) == 0:
        logging.error("The file is empty.")
        print("Error: The file is empty")
        sys.exit(1)

    with open(FILE_NAME, "r") as f:
        e_message = f.read()

    logging.info(f"Read encrypted data from file: {e_message}")

    e_msg_arr = e_message.split(",")

    # The e_message is being decrypted.
    msg = "".join(REVERSED_CYPHER_TABLE[int(code)] for code in e_msg_arr)

    logging.info("Message decrypted successfully.")
    logging.info(f"Decrypted message: {msg}")
    return msg

def main():
    if len(sys.argv) < 2:
        logging.error("Usage: python program.py encrypt|decrypt")
        print("Usage: python program.py encrypt|decrypt")
        sys.exit(1)

    command = sys.argv[1].lower()
    if "encrypt" == command:
        print("Encrypted message: " + encrypt())
    elif command == "decrypt":
         print("Decrypted message: " + decrypt())
    else:
        logging.error("Type encrypt or decrypt only.")
        print("type encrypt or decrypt only")
if __name__ == "__main__":
    main()
    logging.shutdown()
