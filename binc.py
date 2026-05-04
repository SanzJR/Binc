colors = [
# Monday
"GREEN","YELLOW","GREEN","BROWN","BLUE","PINK","BLUE","YELLOW","ORANGE",
"CREAM","ORANGE","RED","WHITE","BLUE","WHITE","BLUE","BLUE","BLUE","GREEN",

# Tuesday 
"ASH","BROWN","GREEN","BROWN","BLUE","BLUE","BLUE","PINK","PINK","ORANGE",
"ORANGE","RED","WHITE","BLUE","WHITE","WHITE","BLUE","BLUE","BLUE",
# (fix typos: ARSH->ASH, BLEW->BLUE)

# Wednesday
"GREEN","YELLOW","GREEN","BROWN","BLUE","PINK","RED","YELLOW","ORANGE",
"RED","ORANGE","RED","BLUE","BLUE","WHITE","BLUE","BLUE","WHITE","WHITE",

# Thursday
"BLUE","BLUE","GREEN","WHITE","BLUE","BROWN","PINK","YELLOW","ORANGE",
"CREAM","ORANGE","RED","WHITE","BLUE","WHITE","BLUE","BLUE","BLUE","GREEN",

# Friday
"GREEN","WHITE","GREEN","BROWN","BLUE","BLUE","BLACK","WHITE","ORANGE",
"RED","RED","RED","WHITE","BLUE","WHITE","BLUE","BLUE","BLUE","WHITE"
]

from collections import Counter

freq = Counter(colors)
print("Frequency: ", freq)

# Most Worn Color
mode = freq.most_common(1)
print("Mode: ", mode)



sorted_colors = sorted(colors)
median = sorted_colors[len(sorted_colors)//2]
print("Median: ", median)


unique_colors = list(set(colors))
mapping = {c:i for i,c in enumerate(unique_colors)}

numeric = [mapping[c] for c in colors]

# Bonus
import statistics
variance = statistics.variance(numeric)
print("Variance: ", variance)

# Probability of red
prob_red = freq["RED"] / len(colors)
print("Red as probability: ", prob_red)


def recursive_search(arr, target, index=0):
    if index >= len(arr):
        return -1
    if arr[index] == target:
        return index
    return recursive_search(arr, target, index+1)

print("Recursive search : ",recursive_search([1,2,3,4,5], 4))



import random

binary = ''.join(str(random.randint(0,1)) for _ in range(4))
decimal = int(binary, 2)

print(binary, decimal)




a, b = 0, 1
total = 0

for _ in range(50):
    total += a
    a, b = b, a + b

print(total)