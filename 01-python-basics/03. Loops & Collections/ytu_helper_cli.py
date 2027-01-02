def try_to_idr(jumlah_try: float, kurs: float = 470.00) -> float:
    return jumlah_try * kurs


def grading(score: float) -> str:
    if 90 <= score <= 100:
        return "AA"
    elif 70 <= score <= 90:
        return "BB"
    elif 50 <= score <= 70:
        return "CC"
    else:
        return "not passed the course"
    return "not valid"


def unique_word(word: str) -> set[str]:  # output jadi
    return set(word.lower().strip().split())


def shows_contact(contact: list[dict[str, str | None]]) -> None:
    if not contact:
        print("contact not found")
        return
    for i, user in enumerate(contact, start=1):
        name = user.get("name", "without name")
        status = user.get("status", "without status")
        number = user.get("contact") or "not filled yet"
        grade = user.get("grade") or "-"

        print(f"{i}. {name} is {status} with {number} and has {grade} grade")


def main() -> None:
    user_contact: list[dict] = [
        {
            "name": "Mehmet",
            "status": "STUDENT",
            "number": "+905321112233",
            "grade": "AA",
        },
        {
            "name": "Ahmet",
            "status": "TEACHER",
            "number": "+905334445566",
            "grade": "BB",
        },
        {"name": "Bagas", "status": "STUDENT", "number": None, "grade": "CC"},
        {"name": "Budi", "status": "STAFF", "number": "+628123456789", "grade": "AA"},
        {"name": "Agus", "status": "GUEST", "number": None, "grade": None},
    ]

    while True:
        print("Main menu")
        print("1. try_to_idr")
        print("2. grading")
        print("3. shows_contact")
        print("4. unique_word")
        print("5. exit")

        selection = input("select the menu (1-5): ")

        if selection == "1":
            try_amount = float(input("input your turkish lira balance: "))
            convert = try_to_idr(try_amount)
            print(f"{try_amount:.0f} TRY = Rp {convert:,.0f}")

        elif selection == "2":
            name = input("what is your name: ").strip().title()
            status = input("what is your role: ").strip().upper()
            number = input("your phone number (leave blank if unavailable)").strip()
            phone = number if number else None
            score = float(input("input your score"))
            grade = grading(score)

            user_contact.append(
                {
                    "name": name,
                    "status": status,
                    "number": phone,
                    "grade": grade,
                }
            )

            print(f"hei {name}, your information is recorded to the system")

        elif selection == "3":
            shows_contact(user_contact)

        elif selection == "4":
            word = input("input the words")
            unique = unique_word(word)
            print(f"{unique} is found")

        elif selection == "5":
            print("see you next time")
            break

        else:
            print("please type only 1-5")


if __name__ == "__main__":
    main()
