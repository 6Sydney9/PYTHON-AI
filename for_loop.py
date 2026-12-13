"""for i in range(5):  # ทำซ้ำ 5 ครั้ง
    print("Hello python")


for i in range(1 ,6):  # ช่วงคู่อันดับ
    print(i)
#range (start, stop, step) _stop - ตัวหลังของตัวที่เราจะให้หยุด



# ลองรวมกัน
for i in range(1 ,11):
    print("Hello python" , i)





for i in range(1 ,11):
    if i == 5:
        break # คือการให้หยุดสิ่งที่ทำตรงไว้จุดนั้นเลย
    print("Hello python" , i)

"""



# แปะ เด้วมาตรวจ

"""for i in range(5):
    print("Hello python")
for i in range(1 ,11):
    print("HELLO PYTHON", i)
#range (start, stop, step)
"""



print("====== break ======")
for i in range(1, 11):
    if i == 5:
        break
    print("Hello Python", i)
print("====== Continue ======")
for i in range(1, 11):
    if i == 5:
        continue
    print("Hello Python", i)