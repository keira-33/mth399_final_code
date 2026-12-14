
#coding from csc 265 - sieve for prime generation was recommended 
# POTENTIAL PROBLEM: SIEVES WAS RECOMMENDED BUT basically anything over 150 is slow to generate 
def sieve_eras(n_min, n_max):
    #let's write code that starts with [2,...,n]
    #and then systematically pulls off the primes and cancels the 
    #compositives (Sieve of Erastosthenes)
    start=list(range((n_min**2),(2*(n_max**2))))
    primes=[]

    #while you have numbers to consider
    while len(start)>0:
        #pop from the beginning and add to primes
        current= start.pop(0)
        primes.append(current)
        #update start to remove any value divisible by 
        for item in start:
            if item %current ==0:
                start.remove(item)
        #what you just popped out. 
    return primes

def writePrimesToFile(val, p):
    #smallest n is 2 --> n = 100 so range would just be in (n_min^2 to 2*n_max^2)
    pass

def main():
    primes = sieve_eras(2,250)
    with open("primes.txt", "w", encoding="utf-8") as file:

        file.write("\n".join(str(p) for p in primes))

if __name__ == "__main__":
    main()