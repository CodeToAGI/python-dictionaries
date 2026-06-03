# ============================================================
# CodeToAGI -- Episode 9: Dictionaries
# GitHub : https://github.com/CodeToAGI/python-course
# ============================================================
# Try the challenge yourself FIRST before looking at this!
# ============================================================

# Part 1: Student Report Card (shown in video)
def report_card(name, grades):
    student = {
        "name":   name,
        "grades": grades
    }
    student["average"] = sum(grades) / len(grades)
    student["highest"] = max(grades)
    student["lowest"]  = min(grades)
    avg = student["average"]
    student["grade"] = "A" if avg >= 90 else "B" if avg >= 80 else "C" if avg >= 70 else "F"

    print("\n" + "="*38)
    print("  CodeToAGI -- Student Report Card")
    print("="*38)
    for k, v in student.items():
        print(f"  {k:<10}: {v}")
    print()


# Part 2: Contact Book (your challenge!)
def contact_book():
    contacts = {}
    print("\n" + "="*38)
    print("  Contact Book Manager")
    print("="*38)
    for i in range(3):
        name  = input(f"  Contact {i+1} name  : ")
        phone = input(f"  Contact {i+1} phone : ")
        contacts[name] = phone

    print("\n  --- Your Contacts ---")
    for name, phone in contacts.items():
        print(f"  {name}: {phone}")

    search = input("\n  Search contact by name: ")
    result = contacts.get(search)
    if result:
        print(f"  Found: {search} -> {result}\n")
    else:
        print(f"  Contact not found.\n")


if __name__ == "__main__":
    report_card("Ali", [85, 92, 78, 95, 88])
    contact_book()
