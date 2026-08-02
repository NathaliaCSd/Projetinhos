#Write a function that takes a list of words (strings). 
# It should return a tuple containing three integers, 
# representing the length of the shortest word, the length of the longest word, 
# and the average word length.

def lenght(*args):
    longest = 0
    shortest = 0
    average = 0

    
    for word in args:
        if len(word) > longest:
            longest = len(word)
        elif len(word) < shortest or shortest == 0:
            shortest = len(word)
        
    average = (longest + shortest) / 2
    
    return longest, shortest, average


words = ["hello", "world", "python", "programming", "is", "fun"]

print(lenght(*words))