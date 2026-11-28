from Adapters.School.Parser_learningsuite import *
#All Tests Created

#all tests
def test_all():
    test_line_getter()
    test_types_learningsuite()
    test_names_learningsuite()
    test_score_learningsuite()
    test_due_learningsuite()
    print("All Tests Passed")

def test_line_getter():
    test_file = "Examples/cs404/1_cs404_learningsuite.txt"
    test_lines = [
        "Quizzes",
        "20%",
        "Quiz 1: The Golden Rule",
        "0.0",
        "/",
        "10",
        "0 /",
        "3.3%",
        "Quiz 2: Kant",
        "10.0",
        "/",
        "10",
        "3.3 /",
        "3.3%",
        "Quiz 3: Unfair Advantage",
        "10.0",
        "/",
        "10",
        "3.3 /",
        "3.3%",
        "Quiz 4: Neutralization",
        "10.0",
        "/",
        "10",
        "3.3 /",
        "3.3%",
        "Chapter 8 Deception and Honesty Pop Quiz",
        "10.0",
        "/",
        "10",
        "3.3 /",
        "3.3%",
        "Pop quiz",
        "/",
        "8.5",
        "3.3%",
        "Reading Summaries",
        "4%",
        "Summary I: Egoism",
        "10.0",
        "/",
        "10",
        "1.3 /",
        "1.3%",
        "Summary II: Common Morality and Computing",
        "10.0",
        "/",
        "10",
        "1.3 /",
        "1.3%",
        "Summary III: Ethics and Self-Deception",
        "10.0",
        "/",
        "10",
        "1.3 /",
        "1.3%",
        "Analyses",
        "10%",
        "Analysis I: Prima Facie Duties",
        "34.0",
        "/",
        "40",
        "4.3 /",
        "5%",
        "Analysis II: Neutralizations",
        "/",
        "40",
        "5%",
        "Group Presentation",
        "20%",
        "Written Report",
        "/",
        "60",
        "10%",
        "Oral Presentation",
        "/",
        "20",
        "10%",
        "Exams",
        "45%",
        "Exam I",
        "99.0",
        "/",
        "100",
        "19.8 /",
        "20%",
        "Final Exam",
        "/",
        "100",
        "25%",
        "Attendance/Participation",
        "1%",
        "Attendance",
        "/",
        "25",
        "1%"
        ]
    lines = line_getter(test_file)
    for i, (a, b) in enumerate(zip(lines, test_lines)):
        assert a == b, f"Mismatch at index {i}: {a} != {b}"
    return lines
#cs404
def test_types_learningsuite():
    lines = test_line_getter()
    test_type_list = [
        "Quizzes",
        "Quizzes",
        "Quizzes",
        "Quizzes",
        "Quizzes",
        "Quizzes",
        "Reading Summaries",
        "Reading Summaries",
        "Reading Summaries",
        "Analyses",
        "Analyses",
        "Group Presentation",
        "Group Presentation",
        "Exams",
        "Exams",
        "Attendance/Participation"
    ]
    task_weights_types = [("Quizzes", 20), ("Reading Summaries", 4), ("Analyses", 10), ("Group Presentation", 20), ("Exams", 45),("Attendance/Participation", 25)]
    type_list = types_learningsuite(lines, task_weights_types)
    for i, (a, b) in enumerate(zip(test_type_list, type_list)):
        assert a == b, f"Mismatch at index {i}: {a} != {b}"
    return type_list
#cs404
def test_names_learningsuite():
    lines = test_line_getter()
    test_name_list = [
        "Quiz 1: The Golden Rule",
        "Quiz 2: Kant",
        "Quiz 3: Unfair Advantage",
        "Quiz 4: Neutralization",
        "Chapter 8 Deception and Honesty Pop Quiz",
        "Pop quiz",
        "Summary I: Egoism",
        "Summary II: Common Morality and Computing",
        "Summary III: Ethics and Self-Deception",
        "Analysis I: Prima Facie Duties",
        "Analysis II: Neutralizations",
        "Written Report",
        "Oral Presentation",
        "Exam I",
        "Final Exam",
        "Attendance"
    ]
    task_weights_types = [("Quizzes", 20), ("Reading Summaries", 4), ("Analyses", 10), ("Group Presentation", 20), ("Exams", 45),("Attendance/Participation", 25)]
    name_list = names_learningsuite(lines, task_weights_types)
    for i, (a, b) in enumerate(zip(test_name_list, name_list)):
        assert a == b, f"Mismatch at index {i}: {a} != {b}"
    return name_list
#cs404
def test_score_learningsuite():
    lines = test_line_getter()
    test_score_list = [
        10,
        10,
        10,
        10,
        10,
        8.5,
        10,
        10,
        10,
        40,
        40,
        60,
        20,
        100,
        100,
        25
    ]
    score_list = score_learningsuite(lines)
    for i, (a, b) in enumerate(zip(test_score_list, score_list)):
        assert a == b, f"Mismatch at index {i}: {a} != {b}"
    return score_list
#cs404
def test_due_learningsuite():
    test_file = "Examples/cs404/2_cs404_learningsuite.txt"
    lines = line_getter(test_file)
    test_due_list = [
        "Jan 20 12:30 pm MST",
        "Jan 29 3:45 pm MST",
        "Mar 3 12:30 pm MST",
        "Mar 3 12:40 pm MST",
        "Mar 10 12:30 pm MDT",
        "Mar 17 12:45 pm MDT",
        "Jan 22 12:30 pm MST",
        "Feb 12 12:30 pm MST",
        "Mar 12 11:59 pm MDT",
        "Feb 5 12:30 pm MST",
        "Mar 19 12:30 pm MDT",
        "Apr 8 11:59 pm MDT",
        "Apr 15 11:59 pm MDT",
        "Feb 23 10:00 pm MST",
        "Apr 15 10:00 pm MDT",
        "Apr 8 11:59 pm MDT"
    ]
    due_list = due_learningsuite(test_file)
    for i, (a, b) in enumerate(zip(test_due_list, due_list)):
        assert a == b, f"Mismatch at index {i}: {a} != {b}"
    return due_list

