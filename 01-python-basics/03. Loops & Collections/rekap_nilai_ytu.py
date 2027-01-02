def name_input() -> str:
    while True:
        name = input("input your fullname (type finish for complete): ").strip().title()
        if name:
            return name
        print("name cannot be empty!")


def score_input() -> float:
    while True:
        score = float(input("input your score: "))
        if 0 <= score <= 100:
            return score
        print("score must be between 0 and 100")


def course_input() -> list[str]:
    while True:
        raw = input("input your course(separate with comma): ").strip().lower()
        if raw:
            courses = [c.strip().title() for c in raw.split(",") if c.strip()]
            if courses:
                return courses
        print("input at least one course")


def grading(score: float) -> str:
    if 80 < score < 100:
        return "AA"
    elif 60 < score < 80:
        return "BB"
    elif 40 < score < 60:
        return "c"
    else:
        return "not passed the course"


def score_graph(score: float) -> str:
    return "#" * int(score // 10)

def show_recap (students: list[dict]) -> None:
    if not students:
        print("\n students data is unavailable")
        return

    print("===Student Grade Recap===")
    total_score = 0.0
    all_course: set[str] = set()

    for i, stud in enumerate(students, start=1):
        name = stud.get("name","without name")
        score = stud.get("score",0.0)
        grade = stud.get ('grade','-')
        course = stud.get ('course', [])

        total_score += score
        all_course.update(course)

        bar = score_graph(score)
        print(f"{i}. {name} | score: {score} | grade: {grade} | graph: {bar} | course: {', '.join(course)}")

        average = total_score / len(students)
        print(f"\n average score: {average:.2f}")
        print(f"\n all course: {all_course}")

""" def input_data(std: list[dict]) -> None:
    for i, stud in enumerate(std, start=1):
        name = stud.get(name_input(), "name is unavailable")
        score = stud.get(score_input(), "score is unavailable")
        grade = stud.get(grading(score), "cannot retrieve the score")
        course = stud.get(course_input(), "course is unavailable")

        print(
            f"hello {name}, your score is {score} with {grade}, your course is {course}"
        ) """


def main() -> None:
   """  stud_list: list[dict] = [
        {"name": "", "score": "", "grade": "", "course": ""},
        {"name": "", "score": "", "grade": "", "course": ""},
        {"name": "", "score": "", "grade": "", "course": ""},
        {"name": "", "score": "", "grade": "", "course": ""},
    ] """

   stud_list: list[dict] = []

   while True:
       name = name_input()
       if name.lower() == 'finish':
           break

       score = score_input()
       grade = grading(score)
       courses =  course_input()

       stud_list.append({
           'name':name,
           'score':score,
           'grade':grade,
           'course':courses,
       })
       print(f" data {name} saved")
       show_recap(stud_list)

if __name__ == '__main__':
    main()

