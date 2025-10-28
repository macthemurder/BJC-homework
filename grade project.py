import os, hashlib, getpass

def pause():
  input("Press Enter to continue...")

def record_append():
  try:
    with open(file_chosen, "r+") as f:
      while True:
        student_full_name = input("Full name of student: ").split()
        record_empty = False
        try:
          if student_full_name[0] and student_full_name[1]:
            pass
        except IndexError:
          print("Full name not provided or malformed.")
          record_empty = True
          pause()
          continue
        f.seek(0)
        if any("," in field for field in student_full_name):
          print("Please do not enter any commas.")
          pause()
          continue
        f.seek(0)
        if not record_empty:
          for line in f:
            if student_full_name[0] == line.split(",")[1] and student_full_name[1] == line.split(",")[0]:
              print("That student is already in the database.")
              pause()
              return
        student_grade = input("Grade of student: ").strip()
        if "," in student_grade:
          print("Please do not enter any commas.")
          pause()
          continue
        f.seek(0, 2)
        f.write(student_full_name[1].capitalize() + "," + student_full_name[0].capitalize() + "," + student_grade + "\n")
        add_new_student = input("Add another student? (y/n) ").strip().lower()
        if add_new_student == "n":
          break
  except FileNotFoundError:
    print("The requested database does not exist.")
    pause()

def record_view():
  try:
    with open(file_chosen) as f:
      while True:
        print("Students in " + file_chosen + ":")
        f.seek(0)
        for line in f:
          try:
            print(line.split(",")[1])
          except IndexError:
            print("This database might be corrupted. Please review the file manually.")
            pause()
            return
        student_first_name = input("Enter student name to view grade: ").strip().capitalize()
        if "," in student_first_name:
          print("Please do not enter any commas.")
          pause()
          continue
        elif student_first_name == "":
          break
        f.seek(0)
        if not any(student_first_name in line.split(",")[1] for line in f):
          print("That student is not in the current database.")
          pause()
        f.seek(0)
        for line in f:
          if line.split(",")[1].startswith(student_first_name):
            print(line.split(",")[2].strip())
        view_new_student = input("View another student? (y/n) ").strip()
        if view_new_student == "n":
          break
  except FileNotFoundError:
    print("The requested database does not exist.")
    pause()

def record_reset():
  authentication_hash = "8a81c03957705caeceb1c2f201533609bec95d9a1c8bdcefad5bf96aad64295d8ce486e943dc82f1ea503ee48663d7a1f52ef99aba87b0c9f1fbb913a81a0925"
  try:
    with open(file_chosen, "r+") as f:
      password_trial = hashlib.sha512(getpass.getpass(prompt="Please enter the record admin password: ", echo_char="*").strip().encode()).hexdigest()
      if authentication_hash == password_trial:
        reset_verified = input("Are you sure you want to reset the database? (y/n) ").strip()
        if reset_verified == "y":
          f.truncate(0)
          print("The database has been reset.")
          pause()
        else:
          print("Database reset request cancelled.")
          pause()
      else:
        print("Authentication failed. Returning to the main menu.")
        pause()
  except FileNotFoundError:
    print("The requested database does not exist.")
    pause()

f_extension = ".lst"

files = os.listdir(os.path.dirname(os.path.abspath(__file__)))
print("Available files today:")

for file in files:
  if file.endswith(f_extension):
    print(file)

while True:
  print()
  print("What would you like to do?")
  print("(A)dd a student")
  print("(V)iew students and grades")
  print("(R)eset file (requires password)")
  print("(Q)uit the utility")
  operation = input("Please select the desired operation via its letter: ").strip().upper()
  if operation == "Q":
    print("Quitting...")
    break
  else:
    file_chosen = input("Please enter the file NAME: ").strip().lower() + ".lst"
  match operation:
    case "A":
      record_append()
    case "V":
      record_view()
    case "R":
      record_reset()
    case _:
      print("This operation is invalid. Please try again.")
      pause()