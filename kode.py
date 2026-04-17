def get_student_data():
    name = input("Masukkan nama: ")
    student_id = input("Masukkan NIM: ")
    return {
        "name": name,
        "id": student_id
    }

def display_student(student):
    print(f"Nama: {student['name']}")
    print(f"NIM: {student['id']}")

def greet_student(student):
    print(f"Halo {student['name']}, selamat datang di SIAKAD!")

def main():
    student = get_student_data()
    display_student(student)
    greet_student(student)

if __name__ == "__main__":
    main()