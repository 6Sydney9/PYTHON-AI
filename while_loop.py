# while_loop - ถ้าถูกเงื่อนไขจะเกิด infinity loop
# i += 5 (รูปเขียนย่อ รูปเต็ม i = i + 5) คือ ใส่ค่าแล้วเอากลับเข้าไปตรวจเงื่อนไขใน loop เอาค่าไปวนซ้ำ (ใช้ให้ loop หยุดทำงานได้)


i = 1
while i <= 5:
    print("Hello Python", i)
    i += 1
print("Exit loop")

# ctrl c ใช้ออก inf loop หยุดทุกโปรแกรมที่ทำ 