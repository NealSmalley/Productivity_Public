from Adapters.School.Parser_canvas import *
from Adapters.School.Parser_learningsuite import line_getter

#All Tests Created

test_file = "Examples/cs312/cs312_canvas.txt"
lines = line_getter(test_file)
task_type_list = ["Homework Assignments", "Projects", "Assignments", "Practice", "Midterm", "Final"]

#all tests
def test_all():
    test_types_canvas()
    test_names_canvas()
    test_date_canvas()
    test_score_canvas()
    print("All Tests Passed")


#cs312
def test_types_canvas():
    types_list = assign_types_canvas(lines, task_type_list)
    test_type_list = [
        "Homework Assignments",
        "Homework Assignments",
        "Homework Assignments",
        "Homework Assignments",
        "Homework Assignments",
        "Homework Assignments",
        "Homework Assignments",
        "Homework Assignments",
        "Projects",
        "Assignments",
        "Homework Assignments",
        "Homework Assignments",
        "Projects",
        "Assignments",
        "Homework Assignments",
        "Projects",
        "Assignments",
        "Homework Assignments",
        "Homework Assignments",
        "Homework Assignments",
        "Homework Assignments",
        "Projects",
        "Assignments",
        "Homework Assignments",
        "Homework Assignments",
        "Projects",
        "Assignments",
        "Homework Assignments",
        "Projects",
        "Assignments",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Midterm",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice",
        "Practice"
    ]
    for i, (a, b) in enumerate(zip(types_list, test_type_list)):
        assert a == b, f"Mismatch at index {i}: {a} != {b}"
    return types_list

#cs312
def test_names_canvas():
    name_list = names_canvas(lines, task_type_list)
    test_name_list = [
        "HW 0 Part 1: Syllabus Quiz",
        "HW 0 Part 2: Course Set Up Quiz",
        "HW 0 Part 3: Project Instructions Quiz",
        "RSA Homework 1 Written",
        "RSA Homework 1: Big O, Fib",
        "RSA Homework 2: ModExp",
        "RSA Homework 3: RSA",
        "Graph Homework 1: DFS",
        "Project RSA and Primality",
        "Project RSA and Primality Requirements Quiz",
        "Graph Homework 2: DAGs",
        "Graph Homework 3: Dijkstra",
        "Project SCC",
        "Project SCC Requirements Quiz",
        "Graph Homework 4: Bellman-Ford",
        "Project Dijkstras",
        "Project Dijkstras Requirements Quiz",
        "DVCQ Homework 1: Master Theorem",
        "DVCQ Homework 2: Convex Hull",
        "Greedy Homework 1: Huffman",
        "DP Homework 1 Written",
        "Project Convex Hull",
        "Project Convex Hull Requirements Quiz",
        "DP Homework 2: Alignment",
        "DP Homework 3: Knapsack",
        "Project Alignment",
        "Project Alignment Requirements Quiz",
        "DP Homework 4: Matrix Mult/Floyd Warshall",
        "Project LeetCode",
        "Project LeetCode Requirements Quiz",
        "DP Homework 1 Answer Key",
        "DP Homework 2 Answer Key",
        "DP Homework 3 Answer Key",
        "DP Homework 4 Answer Key",
        "DVCQ Homework 1 Answer Key",
        "DVCQ Homework 2 Answer Key",
        "Graph Homework 1 Answer Key",
        "Graph Homework 2 Answer Key",
        "Graph Homework 3 Answer Key",
        "Graph Homework 4 Answer Key",
        "Greedy Homework 1 Answer Key",
        "LP Homework 1 Answer Key",
        "LP Homework 2 Answer Key",
        "Midterm 1",
        "Practice Graph Homework 1: DFS",
        "Practice Graph Homework 2: DAGs",
        "Practice Graph Homework 3: Dijkstra",
        "Practice Graph Homework 4: Bellman-Ford",
        "Practice Math Arithmetic Check",
        "Practice RSA Homework 1: Big O, Fib",
        "Practice RSA Homework 2: ModExp",
        "Practice RSA Homework 3: RSA",
        "RSA Homework 1 Answer Key",
        "RSA Homework 2 Answer Key",
        "RSA Homework 3 Answer Key",
        "Search Homework 1 Answer Key",
        "Search Homework 3 Answer Key",
        "Search Homework 4 Answer Key",
        "Search Homework 5 Answer Key",
        "Time and Space Complexity Practice(Optional)"
    ]
    for i, (a, b) in enumerate(zip(name_list, test_name_list)):
        assert a == b, f"Mismatch at index {i}: {a} != {b}"
    return name_list

#cs312
def test_date_canvas():
    due_list = due_canvas(lines, task_type_list)
    test_due_list = [
        "Jan 12 by 11:59pm",
        "Jan 12 by 11:59pm",
        "Jan 12 by 11:59pm",
        "Jan 14 by 11:59pm",
        "Jan 14 by 11:59pm",
        "Jan 19 by 11:59pm",
        "Jan 21 by 11:59pm",
        "Jan 28 by 11:59pm",
        "Jan 28 by 11:59pm",
        "Jan 28 by 11:59pm",
        "Feb 2 by 11:59pm",
        "Feb 4 by 11:59pm",
        "Feb 4 by 11:59pm",
        "Feb 4 by 11:59pm",
        "Feb 9 by 11:59pm",
        "Feb 18 by 11:59pm",
        "Feb 18 by 11:59pm",
        "Feb 23 by 11:59pm",
        "Feb 25 by 11:59pm",
        "Mar 2 by 11:59pm",
        "Mar 4 by 11:59pm",
        "Mar 4 by 11:59pm",
        "Mar 4 by 11:59pm",
        "Mar 9 by 11:59pm",
        "Mar 11 by 11:59pm",
        "Mar 11 by 11:59pm",
        "Mar 11 by 11:59pm",
        "Mar 16 by 11:59pm",
        "Mar 25 by 11:59pm",
        "Mar 25 by 11:59pm"
    ]
    for i, (a, b) in enumerate(zip(due_list, test_due_list)):
        assert a == b, f"Mismatch at index {i}: {a} != {b}"
    return due_list

#cs312
def test_score_canvas():
    score_list = score_canvas(lines, task_type_list)
    test_score_list = [
        29,
        9,
        24,
        10,
        10,
        10,
        10,
        15,
        100,
        0,
        10,
        7,
        100,
        0,
        10,
        100,
        0,
        14,
        10,
        10,
        10,
        100,
        0,
        10,
        20,
        100,
        0,
        14,
        100,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        100,
        15,
        10,
        7,
        10,
        0,
        10,
        10,
        10,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        12
    ]
    for i, (a, b) in enumerate(zip(score_list, test_score_list)):
        assert a == b, f"Mismatch at index {i}: {a} != {b}"
    return score_list

# I ignored recursive_score() because it was part of score_canvas()


