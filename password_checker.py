
attempts = 0
while attempts < 3:
    n = input("Enter the Password")
    if n == "3399":
        print("password Accepted")
        break
    else:
        print("Password incorrect")
        
        attempts += 1
    if attempts == 3:
        
        print("locked")
