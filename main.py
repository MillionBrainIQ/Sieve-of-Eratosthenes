import math

n = int(input("Provide a positive number:  "))

prime_list = list(range(1, n + 1))


is_prime = [True] * (n + 1)


is_prime[0] = False
is_prime[1] = False

for p in range(2, math.floor(math.sqrt(n)) + 1):
    
    if is_prime[p]:
        
        for i in range(p * p, n + 1, p):
            is_prime[i] = False

prime_list = []
for i in range(n + 1):
    if is_prime[i]:
        prime_list.append(i)
            
print(f"The number of primes less than or equal to {n} is {len(prime_list)}\n\n{prime_list}")
