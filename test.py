"""name = input("Enter your name : ")
print(name)
"""
pws = input()
pws1 = "password"
i = 1
while i <= 5:
    print(pws) #ปริ้นสิ่งที่เรา input
    print ("wrong", i , "/5")
    i += 1
    pws = input()
    if pws == pws1:
        print("pass")
        print("Exit loop")
        break
    
