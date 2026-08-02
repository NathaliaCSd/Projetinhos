
#splat. util quando a funcao recebe um numero indefinido de args 
def mysum(*numbers):
    total = 0
    
    for number in numbers:
        total += number
    
    return total 
