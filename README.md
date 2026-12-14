# Purpose
These files contain code to compute a lattice-based encryption system, specifically Learning with Errors (LWE) introduced by Oded Regev. 

# File Directory
- ciphertxt_package.json: The outputted parameters, public keys, secret key, and encrypted text arrays get written as json into this file. 
- generate.py: This is the main computational file which handles all the calculations. 
- plaintext.txt: This is the file containing the plaintext message to be encrypted. 
- prime_generation.py: This is the file used to generate the list of primes that the generate.py file uses. 
- primes.txt: This is the list of prime values that generate.py can pull from. 

# How to Run the Code:
- (Download the zip file.) Open up the code in the final-code-mth399/ terminal.
- Enter the plaintext you want to encode in plaintext.txt.
- Run this command in the terminal: python3 generate.py
- Read the output in the terminal or in ciphertxt_package.json. # mth399_final_code
