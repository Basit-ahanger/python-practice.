count = 0
total = 0
while True:
    n = int(input("Enter a number? "))
    if n == 0:
        break
    total += n
    count += 1
    
if count == 0:
    print("No  number entered")    
else:
    average = total / count
    print("Average:" , average)
    print("Total:" , total)


  
        
