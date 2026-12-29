git init
git add 
git commit -m "Add constants lookup"
git push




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
