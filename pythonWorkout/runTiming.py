#for this exercise, we will assume that you run 10km each day as part of your
#exercise regime. you want to know how long, on average, that run takes 

from pdb import run


quant = 0
runtiming = 0
    
while True:
    try:
        run = input("Enter 10km run time, or 'q' to quit: ")
    except ValueError as e:
        print("Thats not a valid number. Try again or 'q' to quit")
    
    if run == 'q':
        break
    else:
        quant += 1
        runtiming += float(run)
    
average = runtiming / quant 

print(f"Average of {average}, over {quant} runs")