def getSubjects():
    subjects = {}

    for i in range(3):
        print(f"\nEnter details for Subject {i + 1}")

        subject_code = input("Enter subject code: ")
        subject_name = input("Enter subject name: ")

        subjects[subject_code] = subject_name

    return subjects


def displaySubjects(subjects):
    print("\nSubject Details")

    for code, name in subjects.items():
        print(f"Subject Code: {code}")
        print(f"Subject Name: {name}")
        print()


def main():
    subjects = getSubjects()
    displaySubjects(subjects)


if __name__ == "__main__":
    main()