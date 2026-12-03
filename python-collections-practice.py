cricket = {"Ali", "Sara", "Ahmed", "Usman", "Hira"}
football = {"Sara", "Bilal", "Ahmed", "Zain"}
badminton = {"Ali", "Fatima", "Zain", "Hira"}

print("Cricket students:", cricket)
print("All unique students:", cricket.union(football, badminton))
print("Cricket and football:", cricket.intersection(football))
print("Cricket but not football:", cricket.difference(football))
print("All three activities:", cricket.intersection(football, badminton))
cricket.add('Danish')
football.add('Ayesha')
football.remove('Bilal')
print('Add Danish in cricket:',cricket)
print('Add Ayesha in football:',football)
print('Remove Bilal from football:',football)
print('Is sara register for cricket:','Sara' in cricket)
print('Updated cricket:',cricket)
print("Updated football",football)
students = {
     101 : {
        "name": "Ali",
        "age": 18,
        "department": "CS"
    },
    102 : {
        "name": "Sara",
        "age": 19,
        "department": "IT"
    },
    103: {
        "name": "Ahmed",
        "age": 18,
        "department": "CS"
    },
    104: {
        "name": "Fatima",
        "age": 20,
        "department": "IT"
    },
   105: {
        "name": "Usman",
        "age": 19,
        "department": "CS"
    },
}
students[106] = {"name": "Zain", "age": 18, "department": "IT"}
students[101]["age"] = 19
students[104]["department"] = "CS"
print('Name of roll no 102:',students[102]['name'])
print('Depatment of roll no 104:',students[104]['department'])
print('Updated Records',students)
students.pop(103)
print('Final dictionary:',students)
print('CS students names')
cs = 0
for roll_no in students:
  if students[roll_no]["department"] == "CS":
    print(students[roll_no]["name"])
    cs += 1
print('Total cs students:',cs)
it = 0
print('IT students name')
for roll_no in students:
  if students[roll_no]['department'] == 'IT':
    print(students[roll_no]['name'])
    it+=1
print('Total IT students:',it)
lab_schedule = ("Monday", "Wednesday", "Friday", "Saturday")
print('Complete tuple:',lab_schedule)
print('First Day:',lab_schedule[0])
print('Last Day:',lab_schedule[3])
total_day = 0
for i in lab_schedule:
  total_day += 1
print('Number of schedule day:',total_day)
print('Is sunday include in tuple:','Sunday'in lab_schedule)
print('Schedule days:')
for s in lab_schedule:
  print(s)
student_info = ("Hira", 19, "Computer Science", "Karachi")
name,age,department,city = student_info
print('Name',name)
print('Age:',age)
print('Department:',department)
print('City:',city)
print('Subjects:')
courses = ('Python','Database','Networking')
for i in courses:
  print(i)
print('===== Studnet Activity Report =====')
unqiue = cricket | badminton | football
print('Total unique Students:',len(unqiue))
print('Student register for cricket:',len(cricket))
print("Cricket and football:", cricket.intersection(football))
print('Total dictionary records:',len(students))
cs = []
for i in students:
  if students[i]['department'] == 'CS':
    cs.append(students[i]['name'])
print('CS department Students:',cs)
print('Computer lab days:',lab_schedule)
