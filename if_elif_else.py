

# elif - คือ ถ้าเงื่อนไขบนไม่เป็นจริงจะมาตรวจสอบบเงื่อนไขล่าง
# if เฉยๆ คือ ถ้าตรงเงื่อนไขไหนก็จะทำทุกเงื่อนไขเลย

score = int(input("Enter Score : "))
if score >= 80 :
    print("Grade A")
elif score >= 70 :
    print("Grade B")
elif score >= 60 :
    print("Grade C")
elif score >= 50 :
    print("Grade D")
else:
    print("Grade F")