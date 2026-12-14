#Author: Keira Frey
import random
import math
import numpy as np
import matplotlib.pyplot as plt
from sympy import isprime
from bisect import bisect_left, bisect_right
import json


def computeDotProduct(vector1, vector2):
    running_sum = 0
    for i in range(len(vector1)):
        running_sum += vector1[i]*vector2[i]
    return running_sum

### CLAUDE GENERATED FUNCTION | VERIFIED ####
def discrete_gaussian_np(k, sigma, tail=10):
    bound = int(np.ceil(tail * sigma)) 
    support = np.arange(-bound, bound + 1)
    # list/range of values becomes -bound to bound+1
    #below: computers the unnormalized weights of each integer in the support list (larger weights closer to 0)
    probs = np.exp(-support**2 / (2 * sigma**2)) #continous gaussian density function
    probs /= probs.sum() #renormalizes the probs --> makes it so all probabilities sum to 1
    return np.random.choice(support, size=k, p=probs) #list of integers from support based on likelihood of probabilities set up

######### END AI GEN CODE ########

class PublicKeyGenerator:
    def __init__(self, n, primesFile = "primes.txt"):
        self.n = n
        self.primes = self.readInPrimesFile(primesFile)
        self.p = self.generateAPrimePVal()
        self.m = self.computeM()
        self.sigma = self.computeSigma()
        self.s = self.generateSecretVector()
        self.public_keys = self.generatePublicKey()
        
    def generatePublicKey(self):
        if (self.p is None):
            # print("There is no value of p that works. ")
            return
        else:
            #create all m vectors of length n 
            vectors = []
            for i in range(0,self.m):
                tmp = [random.choice(range(0, self.p)) for _ in range(self.n)]
                vectors.append(tmp)
            #generate s
            #generate errors
            errors = discrete_gaussian_np(self.m, self.sigma)
            #errors = discretGaussian(p, m)
            # print("here are my errors:")
            # print(errors)
            #computer b values 
            bs = []
            for i in range(self.m):
                # print(f' this is sub i vecror: {vectors[i]}')
                tmp = (computeDotProduct(vectors[i],self.s)+int(errors[i])) % self.p
                bs.append(tmp)
            #write out all the public keys
            public_keys = []
            for i in range(self.m):
                tmp_list = [vectors[i]]
                tmp_list.append(bs[i])
                public_keys.append(tmp_list)
            return public_keys

    def computeM(self):
        epsilon = 0.00000015
        m = math.floor((1+epsilon)*(self.n+1)*(math.log(self.p)))
        return m 

    def computeSigma(self):
        alpha = 1 / (math.sqrt(self.n) * math.log(self.n)**2)
        return alpha * self.p / math.sqrt(2 * math.pi)

    def generateSecretVector(self):
        return [random.choice(range(0, self.p)) for _ in range(self.n)]
    
    def readInPrimesFile(self, filename):
        list=[]
        with open(filename,'r') as file: 
            for line in file:
                list.append(int(line))
        return list

    def generateAPrimePVal(self):
        #choose p using n: n^2 < p < 2(n^2)
        #p = random.choice(range(n**2, int((2*n**2)+1)))
        primes_list = self.primes
        # print(primes_list)
        n_min = self.n**2
        n_max = int((2*self.n**2))
        # print(n_min,n_max)
        #the bisect modules get the closest value to left or right if the min and max range vals are not primes themselves
        #used bisect instead of binary search for now because I would have to find the closest prime if the max and min vals != prime
        n_min_i = bisect_left(primes_list, n_min)
        n_max_i = bisect_right(primes_list, n_max) 
        # print(n_min_i,n_max_i)
        subset = primes_list[n_min_i : n_max_i + 1]
        p = random.choice(subset)
        # print(p)
        # print(subset)
        return p


class Encryptor:
    def __init__(self, keys):
        self.public_keys = keys.public_keys
        self.m = keys.m
        self.p = keys.p

    def encrypt(self, bit):
        #where the bit is a 0 or a 1
        #pick 2(?) of the public keys sub arrays at random
        i1, i2 = random.sample(range(self.m), 2)
        v1 = self.public_keys[int(i1)]
        v2 = self.public_keys[int(i2)]
        #sum xi+yi for each array (all mod p) = newArray
        sum_vect = []
        for i in range(len(v1[0])):
            sum_vect.append((v1[0][i] + v2[0][i]) % self.p)
        b1 = v1[1]
        b2 = v2[1]
        bSum = b1+b2
        if(int(bit) == 1):
            bSum += math.floor(self.p/2)
        bSum = bSum % self.p
        return sum_vect, bSum



class Decryptor:
    def __init__(self, keys):
        self.s = keys.s
        self.p = keys.p

    def decrypt(self, encryptedArray, encryptedBVal):
        #compute dot product of Array and s
        prod = (computeDotProduct(encryptedArray, self.s)) % self.p 

        #subtract from b sum value (bsum - dot product) = value
        prod = encryptedBVal - prod
        #if value is <0 then add the p value until positive 
        while (prod < 0):
            prod += self.p
        #find range so {0, rounded down of p/2} is your range
        final_result = self.decodeResults(prod)
        #if the value is closer to 0 then --> bit is 0 
        # if the value is closer to right end of range --> bit is 1
        #return bit
        return final_result

    def decodeResults(self, val):
        radii = math.floor(self.p/2)/2
        distance = abs(val-math.floor(self.p/2))
        # print(f'p: {p} and radii: {radii} : and the val is {val}')
        return 1 if distance < radii else 0

###############################################################################
def parseAttempts(zero_attempts, one_attempts, sigma_val):
    # print(zero_attempts)
    # print(one_attempts)
    #sum up the 1s 
    zeros_wrong_count = sum(zero_attempts)
    zeros_pct_wrong = (zeros_wrong_count/len(zero_attempts)) * 100
    # print(f' Zero attempts were wrong {zeros_pct_wrong}% of the time.')

    ones_wrong_count = len(one_attempts)-sum(one_attempts)
    ones_pct_wrong = (ones_wrong_count/len(one_attempts)) *100
    # print(f' One attempts were wrong {ones_pct_wrong}% of the time.')

    with open("testing_results.txt", "w", encoding="utf-8") as file:
            file.write(f'Sigma val: {sigma_val}')
            file.write("\n")
            file.write("Zero attempts: ")
            file.write(",".join(str(z) for z in zero_attempts))
            file.write("\n")
            file.write(f'Zero attempts were wrong {zeros_pct_wrong}% of the time.')
            file.write("\nOne attempts: ")
            file.write(",".join(str(o) for o in one_attempts))
            file.write("\n")
            file.write(f'One attempts were wrong {ones_pct_wrong}% of the time.')
    print("Done. wrote to file!")

def turnPlainTextToBits(text):
    bits = "".join(f"{ord(c):08b}" for c in text)
    return(bits)

def turnBitsIntoPlainText(bits):
    #this assumes there is a space between each byte 
    # text = "".join(chr(int(b, 2)) for b in bits.split()) #convert base-2 to int, then map to character
    if not isinstance(bits, str): #convert list to string
        bits = "".join(str(bit) for bit in bits)

    as_bytes = [bits[i:i+8] for i in range(0, len(bits), 8)]
    text = "".join(chr(int(b, 2)) for b in as_bytes)
    return text

def fullSystem(messageToEncrypt):
    n = random.choice(range(11, 241))
    #n = 11 #for testing!
    print(f'n: {n}')
    keys = PublicKeyGenerator(n)
    enc = Encryptor(keys)
    dec = Decryptor(keys)
    print(f' public keys:{keys.public_keys}')
    print(f's: {keys.s}')
    print(f'm: {keys.m}')
    msgAsBits = turnPlainTextToBits(messageToEncrypt)
    encryptedKeys = []
    for ch in msgAsBits:
        public_vect, b = enc.encrypt(int(ch))
        encryptedKeys.append([public_vect,b])
    print(f'This is the message as encrypted keys: {encryptedKeys}')
    print("\n")
    print("\n")
    print("\n")
    ###################################################
    ######### DECRYPT ##############
    d_bits = []
    for i in range(len(encryptedKeys)):
            public_vect = encryptedKeys[i][0]
            b = int(encryptedKeys[i][1])
            d_bits.append(dec.decrypt(public_vect, b)) #decrypt returns a 1 or a 0
    print(f'Decrypted bits: {d_bits}')
    result = turnBitsIntoPlainText(d_bits)
    print(f'Decrypted plaintext: {result}')
    #####################
    package = {"n": n,"public_keys": keys.public_keys,"s": keys.s,"m": keys.m,"ciphertext": encryptedKeys}
    with open("ciphertxt_package.json", "w", encoding="utf-8") as file:
            json.dump(package, file, indent=2)
            # to read in later w json: package = json.load(file)
    return result


def performMassTest(numOfTests):
    zero_attempts = []
    one_attempts = []
    for i in range(numOfTests):
        # Pick a reasonable value for n, and then generate a public key.
        n = random.choice(range(11, 241))
        keys = PublicKeyGenerator(n)
        enc = Encryptor(keys)
        dec = Decryptor(keys)
        # Encrypt and then decrypt 0 and record the result in a list zero_attempts.
        public_vect, b = enc.encrypt(0)
        zero_attempts.append(dec.decrypt(public_vect, b))
        # Encrypt and then decrypt 1 and record the results in a list one_attempts.
        public_vect, b = enc.encrypt(1)
        one_attempts.append(dec.decrypt(public_vect, b))
    parseAttempts(zero_attempts, one_attempts, keys.sigma)

def main():
    msg = ""
    with open("plaintext.txt",'r') as file: 
                for line in file:
                    msg += line
    fullSystem(msg)
    #performMassTest(100)


if __name__ == "__main__":
    main()