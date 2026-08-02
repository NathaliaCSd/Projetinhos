d = 0
h = input("Enter a hex number to convert to decimal: ")

#pega cada digito separadamente do numero de entrada e calcula 
for power, digit in enumerate(reversed(h)):
    d += int(digit, 16) * (16 ** power)
    
print(d)