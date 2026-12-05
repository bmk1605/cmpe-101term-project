with open ("catalog.txt") as f:
    catalog_lines = f.readlines().split(";")
catalog = {}
for i in range(0,len(catalog_lines)) :
    catalog[catalog_lines[i]] = ""
    for j in range(1,4):
        catalog[catalog_lines[i]] += catalog_lines[j] + ","
    catalog[catalog_lines[i]] += catalog_lines[4]

with open ("student.txt") as f:
    students_lines = f.readlines().split(";")
students = {}
for i in range(0,len(students_lines)):
    students[students_lines[i]] = students_lines[1] + "," + students_lines[2]
    