# Student Record System

import datetime

COURSE_FILE = "courses.txt"
STUDENT_FILE = "students.txt"
PASSED_FILE = "passed.txt"
PROGRAMS = ["CE", "EE", "ET", "ME", "SE"]

# File operations

def load_courses():
    courses = {}
    try:
        f = open(COURSE_FILE, "r")
        rows = f.readlines()
        f.close()
    except:
        print("courses.txt missing.")
        return courses
    i = 0
    while i < len(rows):
        row = rows[i].strip()
        if row != "":
            parts = row.split(",")
            if len(parts) >= 4:
                code = parts[0].strip()
                name = parts[1].strip()
                credit_txt = parts[2].strip()
                if credit_txt.isdigit():
                    credits = int(credit_txt)
                else:
                    credits = 0
                teachers = []
                j = 3
                while j < len(parts):
                    teachers.append(parts[j].strip())
                    j = j + 1
                courses[code] = {"name": name, "credits": credits, "teachers": teachers}
        i = i + 1
    return courses


def load_students():
    students = {}
    try:
        f = open(STUDENT_FILE, "r")
        rows = f.readlines()
        f.close()
    except:
        print("students.txt missing.")
        return students
    i = 0
    while i < len(rows):
        row = rows[i].strip()
        if row != "":
            parts = row.split(",")
            if len(parts) == 7:
                sid = parts[0].strip()
                students[sid] = {
                    "id": sid,
                    "last": parts[1].strip(),
                    "first": parts[2].strip(),
                    "middle": parts[3].strip(),
                    "email": parts[4].strip(),
                    "year": parts[5].strip(),
                    "program": parts[6].strip()
                }
        i = i + 1
    return students


def add_student_line(s):
    line = (s["id"] + "," + s["last"] + "," + s["first"] + "," + s["middle"] + "," +
            s["email"] + "," + s["year"] + "," + s["program"] + "\n")
    f = open(STUDENT_FILE, "a")
    f.write(line)
    f.close()


def load_passed():
    records = []
    try:
        f = open(PASSED_FILE, "r")
        lines = f.readlines()
        f.close()
    except:
        return records
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line != "":
            parts = line.split(",")
            if len(parts) == 4:
                code = parts[0].strip()
                sid = parts[1].strip()
                date_str = parts[2].strip()
                grade_txt = parts[3].strip()
                valid_date = True
                try:
                    datetime.datetime.strptime(date_str, "%Y-%m-%d")
                except:
                    valid_date = False
                if valid_date and grade_txt.isdigit():
                    g = int(grade_txt)
                    records.append({"code": code, "sid": sid, "date": date_str, "grade": g})
        i = i + 1
    return records


def save_passed(records):
    f = open(PASSED_FILE, "w")
    i = 0
    while i < len(records):
        e = records[i]
        line = e["code"] + "," + e["sid"] + "," + e["date"] + "," + str(e["grade"]) + "\n"
        f.write(line)
        i = i + 1
    f.close()


def full_name(student):
    if student["middle"] != "":
        return student["first"] + " " + student["middle"] + " " + student["last"]
    else:
        return student["first"] + " " + student["last"]


def teachers_text(teachers_list):
    text = ""
    i = 0
    while i < len(teachers_list):
        text = text + teachers_list[i]
        if i < len(teachers_list) - 1:
            text = text + ", "
        i = i + 1
    return text


def read_name(prompt, allow_empty):
    """Read a name where the user MUST type it with a capital first letter
       and only letters A–Z/a–z."""
    while True:
        name = input(prompt).strip()

        if name == "":
            if allow_empty:
                return ""
            print("This field cannot be empty.")
            continue

# must start with capital A–Z
        first = name[0]
        if not ("A" <= first <= "Z"):
            print("The name must start with a capital letter.")
            continue

# all characters must be letters
        ok = True
        i = 0
        while i < len(name):
            ch = name[i]
            if not (("A" <= ch <= "Z") or ("a" <= ch <= "z")):
                ok = False
            i = i + 1
        if not ok:
            print("Use letters only, no digits or symbols.")
            continue

        return name

def generate_new_id(students):
    """Generate a new unique 5-digit student ID based on existing ones."""
    max_num = 9999  # so first ID becomes 10000
    for sid in students:
        if sid.isdigit():
            num = int(sid)
            if num > max_num:
                max_num = num

    new_num = max_num + 1
    if new_num > 99999:
        print("Error: cannot assign new student ID.")
        return ""   # empty string means failure

    sid = str(new_num)
    while len(sid) < 5:
        sid = "0" + sid

    if sid in students:
        num = 10000
        while num <= 99999 and (str(num) in students):
            num = num + 1
        if num > 99999:
            print("Error: cannot assign new student ID.")
            return ""   # empty string means failure
        sid = str(num)

    return sid

#Menu

def show_menu():
    print("\nYou may select one of the following:")
    print("1) Add student")
    print("2) Search student")
    print("3) Search course")
    print("4) Add course completion")
    print("5) Show student's record")
    print("0) Exit")
    return input("What is your selection? ")

#1) Add student

def add_student(students):
    print("\nAdd student:")

    # Names
    last = read_name("Last name: ", False)
    first = read_name("First name: ", False)
    middle = read_name("Second name (optional): ", True)

    email = first.lower() + "." + last.lower() + "@lut.fi"

    current_year = datetime.datetime.now().year
    year = str(current_year)

    # Program loop
    while True:
        program = input("Program (CE/EE/ET/ME/SE): ").strip().upper()
        ok = False
        i = 0
        while i < len(PROGRAMS):
            if program == PROGRAMS[i]:
                ok = True
            i = i + 1
        if not ok:
            print("Program must be one of: CE, EE, ET, ME, SE.")
            continue
        break

    # Auto-generate unique 5-digit ID
    sid = generate_new_id(students)
    if sid == "":
        print("Could not create student ID. Student not added.")
        return

    s = {
        "id": sid,
        "last": last,
        "first": first,
        "middle": middle,
        "email": email,
        "year": year,
        "program": program
    }
    add_student_line(s)
    students[sid] = s

    print("\nStudent added:")
    print("Name: " + full_name(s))
    print("ID: " + s["id"])
    print("Email: " + s["email"])
    print("Program: " + s["program"])
    print("Start year: " + s["year"])


#2) Search student

def search_student(students):
    print("\nSearch student:")
    while True:
        q = input("ID or part of name (min 3 letters for name, 0 to cancel): ").strip().lower()
        if q == "0":
            return
        if q == "":
            print("Empty query.")
            continue

        is_id_query = True
        t = 0
        while t < len(q):
            ch = q[t]
            if ch < "0" or ch > "9":
                is_id_query = False
            t = t + 1

# Name query must be at least 3 characters
        if (not is_id_query) and len(q) < 3:
            print("Please type at least 3 characters for name search.")
            continue

# ID query must be exactly 5 digits
        if is_id_query and len(q) != 5:
            print("Student IDs consist of 5 digits only.")
            continue

        found = []
        for sid in students:
            s = students[sid]
            if is_id_query and q == s["id"].lower():
                found.append(s)
            else:
                first_l = s["first"].lower().strip()
                middle_l = s["middle"].lower().strip()
                last_l = s["last"].lower().strip()
                L = len(q)
                pref_first = (len(first_l) >= L and first_l[0:L] == q)
                pref_middle = (len(middle_l) >= L and middle_l[0:L] == q)
                pref_last = (len(last_l) >= L and last_l[0:L] == q)
                contains_first = (q in first_l)
                contains_middle = (q in middle_l)
                contains_last = (q in last_l)
                if not is_id_query:
                    if (pref_first or pref_middle or pref_last or
                        contains_first or contains_middle or contains_last):
                        found.append(s)

        if len(found) == 0:
            print("No matches found. Try again.")
            continue

        i = 0
        while i < len(found):
            s = found[i]
            print(str(i + 1) + ". " + s["id"] + " – " + full_name(s) + " (" + s["program"] + ")")
            i = i + 1
        return

#3) Search course

def search_course(courses):
    print("\nSearch course:")
    while True:
        q = input("Code or part of course/teacher name (min 3 letters for name, 0 to cancel): ").strip().lower()
        if q == "0":
            return
        if q == "":
            print("Empty query.")
            continue

        hits = []

        for code in courses:
            if q == code.lower():
                hits.append(code)

# if at least 3 characters, also search in course names and teacher names
        if len(q) >= 3:
            for code in courses:
                c = courses[code]
                name_low = c["name"].lower()
                if q in name_low and (code not in hits):
                    hits.append(code)
                t_index = 0
                while t_index < len(c["teachers"]):
                    teacher_low = c["teachers"][t_index].lower()
                    if q in teacher_low and (code not in hits):
                        hits.append(code)
                    t_index = t_index + 1
        else:
            if len(hits) == 0:
                print("Give at least 3 characters of the course name or teacher name.")
                continue

        if len(hits) == 0:
            print("No courses found.")
            print("Give at least 3 characters of the course name or teacher name.")
            continue

        i = 0
        while i < len(hits):
            code = hits[i]
            c = courses[code]
            t_text = teachers_text(c["teachers"])
            print(code + ": " + c["name"] + "  Credits: " + str(c["credits"]) +
                  " - Teacher(s): " + t_text)
            i = i + 1
        return

#4) Add course completion

def add_course_completion(students, courses):
    print("\nAdd course completion:")

# Course code loop
    while True:
        code = input("Course code: ").strip()
        if code in courses:
            break
        print("Invalid course code. Try again.")

# Student ID loop
    while True:
        sid = input("Student ID: ").strip()
        if sid in students:
            break
        print("Unknown student ID. Try again.")

# Date loop
    while True:
        date_str = input("Date (YYYY-MM-DD): ").strip()
        valid_date = True
        try:
            d_when = datetime.datetime.strptime(date_str, "%Y-%m-%d")
        except:
            valid_date = False
        if not valid_date:
            print("Date must be YYYY-MM-DD.")
            continue

        today = datetime.datetime.now()
        if d_when > today:
            print("Date cannot be in the future.")
            continue

        delta = today - d_when
        if delta.days > 30:
            print("Date cannot be older than 30 days.")
            continue

        start_year_txt = students[sid]["year"].strip()
        if start_year_txt.isdigit():
            sy = int(start_year_txt)
            start_date = datetime.datetime.strptime(str(sy) + "-01-01", "%Y-%m-%d")
            if d_when < start_date:
                print("Date cannot be before the student's start year.")
                continue
        break

# Grade loop
    while True:
        grade_txt = input("Grade (1-5): ").strip()
        if not grade_txt.isdigit():
            print("Grade must be a number.")
            continue
        g = int(grade_txt)
        if g < 1 or g > 5:
            print("Grade must be between 1 and 5.")
            continue
        break

    records = load_passed()
    pos = -1
    i = 0
    while i < len(records):
        e = records[i]
        if e["code"] == code and e["sid"] == sid:
            pos = i
            break
        i = i + 1

# keep only best grade
    if pos == -1:
        records.append({"code": code, "sid": sid, "date": date_str, "grade": g})
        save_passed(records)
        print("Completion saved.")
    else:
        old = records[pos]
        if g > old["grade"]:
            records[pos] = {"code": code, "sid": sid, "date": date_str, "grade": g}
            save_passed(records)
            print("Improved grade from", str(old["grade"]), "to", str(g))
        elif g == old["grade"]:
            print("Same grade already recorded. No change.")
        else:
            print("Existing grade", str(old["grade"]), "is higher. No change.")

#5) Show student's record

def show_student_record(students, courses):
    print("\nShow student's record:")
    sid = input("Student ID: ").strip()
    if sid not in students:
        print("No such student.")
        return

    s = students[sid]
    print("\nStudent information:")
    print("Name: " + full_name(s))
    print("ID: " + s["id"])
    print("Email: " + s["email"])
    print("Program: " + s["program"])
    print("Start year: " + s["year"])

    records = load_passed()
    mine = []
    i = 0
    while i < len(records):
        if records[i]["sid"] == sid:
            mine.append(records[i])
        i = i + 1

    if len(mine) == 0:
        print("\nNo completed courses.")
        return

    print("\nPassed courses:")
    total_cr = 0
    total_grade = 0
    count = 0

    i = 0
    while i < len(mine):
        e = mine[i]
        code = e["code"]
        grade = e["grade"]
        date_str = e["date"]

        if code in courses:
            c = courses[code]
            cname = c["name"]
            cr = c["credits"]
            t_text = teachers_text(c["teachers"])
        else:
            cname = code
            cr = 0
            t_text = ""

        total_cr = total_cr + cr
        total_grade = total_grade + grade
        count = count + 1

        line = code + "  " + cname + "  Credits: " + str(cr)
        if t_text != "":
            line = line + "  Teacher(s): " + t_text
        line = line + "  Grade: " + str(grade) + "  Date: " + date_str
        print(line)

        i = i + 1

    print("\nTotal credits completed:", total_cr)
    if count > 0:
        avg = total_grade * 1.0 / count
        print("Average grade:", str(avg))

#Main loop(The method of the professor) 

def main():
    course_db = load_courses()
    student_db = load_students()
    while True:
        choice = show_menu()
        if choice == "1":
            add_student(student_db)
        elif choice == "2":
            search_student(student_db)
        elif choice == "3":
            search_course(course_db)
        elif choice == "4":
            add_course_completion(student_db, course_db)
        elif choice == "5":
            show_student_record(student_db, course_db)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid selection.")

if __name__ == "__main__":
    main()
