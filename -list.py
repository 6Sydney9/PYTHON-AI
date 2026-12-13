# [1:3] - ดึงแค่ตน.ก่อน 3 จาก 1
# [:3] - ดึงแค่ตน.ก่อน 3
# ลิสต์ตัวแปรที่เรากำหนด.append("smt") - จะเพิ่ม smt ในลิสต์เรา
# for ตป in ตป:  print(ตป) - จะปริ้นตัวในตป.ออกมาทีละตัว


fruits = ["Apple", "Banana", "Orange", "Pineapple"]

print(fruits)
print(fruits[2])
print(fruits[1:3])
print(fruits[:3])
print(fruits)
fruits.append("Mango")
print(fruits)
for fruit in fruits:
    print(fruit)
print(len(fruits))