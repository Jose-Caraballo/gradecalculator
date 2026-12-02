# Lab11.py
# Reads the course data files and calculates course statistics.

import os
import matplotlib.pyplot as plt

DATA_DIR = "data"


def read_students():
    """Reads data/students.txt and returns a dictionary of id -> name.

    Each line is formatted as a 3 digit id followed by the student's name,
    for example: 174Michael Potter
    """
    students = {}
    file_path = os.path.join(DATA_DIR, "students.txt")
    with open(file_path) as student_file:
        for line in student_file:
            line = line.strip()
            if line == "":
                continue
            student_id = line[:3]
            student_name = line[3:]
            students[student_id] = student_name
    return students


def read_assignments():
    """Reads data/assignments.txt and returns a dictionary of id -> [name, points].

    The file stores three lines for every assignment: the name, then the
    assignment id, then how many points the assignment is worth.
    """
    assignments = {}
    file_path = os.path.join(DATA_DIR, "assignments.txt")

    lines = []
    with open(file_path) as assignment_file:
        for line in assignment_file:
            line = line.strip()
            if line != "":
                lines.append(line)

    for i in range(0, len(lines), 3):
        assignment_name = lines[i]
        assignment_id = lines[i + 1]
        points = int(lines[i + 2])
        assignments[assignment_id] = [assignment_name, points]

    return assignments


def read_submissions():
    """Reads every file in data/submissions and returns a list of submissions.

    Each submission file holds one line formatted as:
    student_id|assignment_id|percent
    """
    submissions = []
    folder_path = os.path.join(DATA_DIR, "submissions")

    for file_name in os.listdir(folder_path):
        if not file_name.endswith(".txt"):
            continue
        with open(os.path.join(folder_path, file_name)) as submission_file:
            for line in submission_file:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split("|")
                student_id = parts[0]
                assignment_id = parts[1]
                percent = float(parts[2])
                submissions.append([student_id, assignment_id, percent])

    return submissions


def find_student_id(students, name):
    """Returns the id of the student with this name, or None if not found."""
    for student_id in students:
        if students[student_id] == name:
            return student_id
    return None


def find_assignment_id(assignments, name):
    """Returns the id of the assignment with this name, or None if not found."""
    for assignment_id in assignments:
        if assignments[assignment_id][0] == name:
            return assignment_id
    return None


def get_assignment_scores(submissions, assignment_id):
    """Returns a list of every percent score earned on one assignment."""
    scores = []
    for submission in submissions:
        if submission[1] == assignment_id:
            scores.append(submission[2])
    return scores


def student_grade(students, assignments, submissions):
    """Option 1: prints a student's grade for the whole course."""
    name = input("What is the student's name: ")
    student_id = find_student_id(students, name)

    if student_id is None:
        print("Student not found")
        return

    points_earned = 0
    for submission in submissions:
        if submission[0] == student_id:
            assignment_points = assignments[submission[1]][1]
            points_earned += submission[2] / 100 * assignment_points

    grade = round(points_earned / 1000 * 100)
    print(str(grade) + "%")


def assignment_statistics(assignments, submissions):
    """Option 2: prints the min, average, and max score for an assignment."""
    name = input("What is the assignment name: ")
    assignment_id = find_assignment_id(assignments, name)

    if assignment_id is None:
        print("Assignment not found")
        return

    scores = get_assignment_scores(submissions, assignment_id)

    average = sum(scores) / len(scores)

    print("Min: " + str(int(min(scores))) + "%")
    print("Avg: " + str(int(average)) + "%")
    print("Max: " + str(int(max(scores))) + "%")


def assignment_graph(assignments, submissions):
    """Option 3: displays a histogram of the scores for an assignment."""
    name = input("What is the assignment name: ")
    assignment_id = find_assignment_id(assignments, name)

    if assignment_id is None:
        print("Assignment not found")
        return

    scores = get_assignment_scores(submissions, assignment_id)

    # Bins of 5 percent spread the scores out so the shape of the
    # distribution is actually visible (all scores fall between 50 and 100).
    plt.hist(scores, bins=range(50, 101, 5))
    plt.title(name + " Scores")
    plt.xlabel("Percent Score")
    plt.ylabel("Number of Students")
    plt.show()


def main():
    students = read_students()
    assignments = read_assignments()
    submissions = read_submissions()

    print("1. Student grade")
    print("2. Assignment statistics")
    print("3. Assignment graph")
    print()
    selection = input("Enter your selection: ")

    if selection == "1":
        student_grade(students, assignments, submissions)
    elif selection == "2":
        assignment_statistics(assignments, submissions)
    elif selection == "3":
        assignment_graph(assignments, submissions)


main()