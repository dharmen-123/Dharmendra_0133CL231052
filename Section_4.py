
    # Section 4 — JSON and API (6 Marks)

# Q8. Create a Student Database using JSON: (3 Marks)
# • Create list of 3 students (name, age, city, marks)
# • Save to 'students.json'
# • Read the file and print only students with marks > 75
# • Handle FileNotFoundError

import json
student=[{"name":"Amit","age":23,"city":"Bhopal","marks":90},
        {"name":"Ajay","age":22,"city":"Reva","marks":88},
        {"name":"Avanish","age":21,"city":"Satna","marks":74}]

with open("student.json","w" ) as f:
    json.dump(student,f,indent=2)

print("Student database create succesfully")

with open("student.json", "r") as f:
    data = json.load(f)
    for s in data:
        if(s['marks']>75):
            print(s['name'])
    

