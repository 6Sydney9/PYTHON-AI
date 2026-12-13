# dic = {'Key':'Value'} - (key เป็นหัวข้อ), (value เป็นค่าในหัวข้อนั้นๆ) - V ใช้ลิสต์[]ได้
# index คือ ตำแหน่งข้อมูล
# ตป.update คือการใส่ข้อมูลเพิ่มใน dict
# โชว์แค่ key หัวข้อในตัวแปร (same as 'values ')
# พิมพ์ดอท (.) เฉยๆ หลังตัวแปรที่กำหนดจะขึ้นให้เลือกว่าจะทำไร



student = {
    "name" : "Alice",
    "age" : 20,
    "city" : "Bangkok",
    "Pet" : ["Dog", "Cat"]    
}
print(student)
print(student["Pet"][1])

student.update({"country" : "Thailand"})
print(student)
print(student.keys())
print(student.values())
print(student.get("Email")) #ถ้าหลัง "Email", "Not found" จะขึ้นเตือนว่า Not found
for k, v in student.items():
    print(k, v)
for k in student.keys():
    print(k)