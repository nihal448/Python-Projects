
class Student:
  def __init__(self,name,roll_no,marks):
    self.name = name
    self.roll_no = roll_no
    self.marks = marks
  def show_details(self):
    print('Name:',self.name)
    print('Roll Number:',self.roll_no)
    print('Marks:',self.marks)
    print('-' * 20)
students = []
while True:
  print('=====  STUDENT MANAGEMENT SYSTEM  =====')
  print('1. Add Student')
  print('2. View All Students')
  print('3. Search Student') 
  print('4. Update Student Marks')
  print('5. Delete Student')
  print('6. Exit')
  choice = int(input('Enter Your Choice:'))
  if choice == 1:
    name = input('Enter Student Name: ')
    rollno = int(input('Enter Roll Number: '))
    mark = int(input('Enter Marks: '))
    add = Student(name,rollno,mark)
    students.append(add)
    print('Student Add Successfully')
  elif choice == 2:
    for i in students:
      i.show_details()
    print('Total Students:',len(students))
  elif choice == 3:
    roll = int(input('Enter Roll Number: '))
    found = False
    for i in students:
      if i.roll_no == roll:
        i.show_details()
        found = True
        break
    if not found:
      print('Record Not Found')
  elif choice == 4: 
    roll = int(input('Enter Roll Number:'))
    found = False
    for i in students:
      if i.roll_no == roll:
        new_marks = int(input('Enter New marks:'))
        i.marks =  new_marks
        found = True
        i.show_details()
        break 
    if not found:
      print('Record Not Found')
  elif choice == 5:
    roll = int(input('Enter Roll Number: '))
    found = False
    for i in students:
      if i.roll_no == roll:
        students.remove(i)
        found = True
        print('Total Students: ',len(students))
        break 
    if not found:
      print("Record Not Found")
  elif choice == 6:
    print('Thanks You!')
    break 
