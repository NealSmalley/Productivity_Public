from Parser_learningsuite import line_getter
from Parser import *

#cs312
def test_parser_for_canvas():
    test_file = "Examples/cs312/cs312_canvas.txt"
    lines = line_getter(test_file)
    task_weights = [("Projects", 45), ("Midterm", 30), ("Final", 15), ("Homework Assignments", 10), ("Assignments", 0),
     ("Practice", 0)]
    web = "canvas"
    assignment_page = None
    class_name = "cs312"
    all_tasks = parsers(lines, task_weights, web, assignment_page, class_name)
    test_all_tasks = [
        ['Project RSA and Primality', 'Projects', 'Jan 28 by 11:59pm', 100, 45, 'cs312'],
        ['Project SCC', 'Projects', 'Feb 4 by 11:59pm', 100, 45, 'cs312'],
        ['Project Dijkstras', 'Projects', 'Feb 18 by 11:59pm', 100, 45, 'cs312'],
        ['Project Convex Hull', 'Projects', 'Mar 4 by 11:59pm', 100, 45, 'cs312'],
        ['Project Alignment', 'Projects', 'Mar 11 by 11:59pm', 100, 45, 'cs312'],
        ['Project LeetCode', 'Projects', 'Mar 25 by 11:59pm', 100, 45, 'cs312'],
        ['Project Backtracking', 'Projects', 'Apr 1 by 11:59pm', 100, 45, 'cs312'],
        ['Project Branch and Bound', 'Projects', 'Apr 13 by 11:59pm', 100, 45, 'cs312'],
        ['Midterm 1', 'Midterm', '', 100, 30, 'cs312'],
        ['Midterm 2', 'Midterm', 'Mar 25 by 12:00am', 100, 30, 'cs312'],
        ['HW 0 Part 1: Syllabus Quiz', 'Homework Assignments', 'Jan 12 by 11:59pm', 29, 10, 'cs312'],
        ['HW 0 Part 2: Course Set Up Quiz', 'Homework Assignments', 'Jan 12 by 11:59pm', 9, 10, 'cs312'],
        ['HW 0 Part 3: Project Instructions Quiz', 'Homework Assignments', 'Jan 12 by 11:59pm', 24, 10, 'cs312'],
        ['RSA Homework 1 Written', 'Homework Assignments', 'Jan 14 by 11:59pm', 10, 10, 'cs312'],
        ['RSA Homework 1: Big O, Fib', 'Homework Assignments', 'Jan 14 by 11:59pm', 10, 10, 'cs312'],
        ['RSA Homework 2: ModExp', 'Homework Assignments', 'Jan 19 by 11:59pm', 10, 10, 'cs312'],
        ['RSA Homework 3: RSA', 'Homework Assignments', 'Jan 21 by 11:59pm', 10, 10, 'cs312'],
        ['Graph Homework 1: DFS', 'Homework Assignments', 'Jan 28 by 11:59pm', 15, 10, 'cs312'],
        ['Graph Homework 2: DAGs', 'Homework Assignments', 'Feb 2 by 11:59pm', 10, 10, 'cs312'],
        ['Graph Homework 3: Dijkstra', 'Homework Assignments', 'Feb 4 by 11:59pm', 7, 10, 'cs312'],
        ['Graph Homework 4: Bellman-Ford', 'Homework Assignments', 'Feb 9 by 11:59pm', 10, 10, 'cs312'],
        ['DVCQ Homework 1: Master Theorem', 'Homework Assignments', 'Feb 23 by 11:59pm', 14, 10, 'cs312'],
        ['DVCQ Homework 2: Convex Hull', 'Homework Assignments', 'Feb 25 by 11:59pm', 10, 10, 'cs312'],
        ['Greedy Homework 1: Huffman', 'Homework Assignments', 'Mar 2 by 11:59pm', 10, 10, 'cs312'],
        ['DP Homework 1 Written', 'Homework Assignments', 'Mar 4 by 11:59pm', 10, 10, 'cs312'],
        ['DP Homework 2: Alignment', 'Homework Assignments', 'Mar 9 by 11:59pm', 10, 10, 'cs312'],
        ['DP Homework 3: Knapsack', 'Homework Assignments', 'Mar 11 by 11:59pm', 20, 10, 'cs312'],
        ['DP Homework 4: Matrix Mult/Floyd Warshall', 'Homework Assignments', 'Mar 16 by 11:59pm', 14, 10, 'cs312'],
        ['Search HW 1: NP', 'Homework Assignments', 'Mar 18 by 11:59pm', 12, 10, 'cs312'],
        ['Search Homework 3 Written: NP-Hard', 'Homework Assignments', 'Mar 30 by 11:59pm', 10, 10, 'cs312'],
        ['Search Homework 4 Written: Set Cover', 'Homework Assignments', 'Apr 1 by 11:59pm', 10, 10, 'cs312'],
        ['Search HW 4 Part 1: Matrix Reduction', 'Homework Assignments', 'Apr 1 by 11:59pm', 10, 10, 'cs312'],
        ['Search HW 4 Part 2: TSP Branch and Bound', 'Homework Assignments', 'Apr 1 by 11:59pm', 11, 10, 'cs312'],
        ['Search Homework 5 Written: Local Search', 'Homework Assignments', 'Apr 6 by 11:59pm', 10, 10, 'cs312'],
        ['Project RSA and Primality Requirements Quiz', 'Assignments', 'Jan 28 by 11:59pm', 0, 0, 'cs312'],
        ['Project SCC Requirements Quiz', 'Assignments', 'Feb 4 by 11:59pm', 0, 0, 'cs312'],
        ['Project Dijkstras Requirements Quiz', 'Assignments', 'Feb 18 by 11:59pm', 0, 0, 'cs312'],
        ['Project Convex Hull Requirements Quiz', 'Assignments', 'Mar 4 by 11:59pm', 0, 0, 'cs312'],
        ['Project Alignment Requirements Quiz', 'Assignments', 'Mar 11 by 11:59pm', 0, 0, 'cs312'],
        ['Project LeetCode Requirements Quiz', 'Assignments', 'Mar 25 by 11:59pm', 0, 0, 'cs312'],
        ['Project Backtracking Requirements Quiz', 'Assignments', 'Apr 1 by 11:59pm', 0, 0, 'cs312'],
        ['Project Branch and Bound Requirements Quiz', 'Assignments', 'Apr 13 by 11:59pm', 0, 0, 'cs312'],
        ['DP Homework 1 Answer Key', 'Practice', '', 0, 0, 'cs312'],
        ['DP Homework 2 Answer Key', 'Practice', '', 0, 0, 'cs312'],
        ['DP Homework 3 Answer Key', 'Practice', '', 0, 0, 'cs312'],
        ['DP Homework 4 Answer Key', 'Practice', '', 0, 0, 'cs312'],
        ['DVCQ Homework 1 Answer Key', 'Practice', '', 0, 0, 'cs312'],
        ['DVCQ Homework 2 Answer Key', 'Practice', '', 0, 0, 'cs312'],
        ['Graph Homework 1 Answer Key', 'Practice', '', 0, 0, 'cs312'],
        ['Graph Homework 2 Answer Key', 'Practice', '', 0, 0, 'cs312'],
        ['Graph Homework 3 Answer Key', 'Practice', '', 0, 0, 'cs312'],
        ['Graph Homework 4 Answer Key', 'Practice', '', 0, 0, 'cs312'],
        ['Greedy Homework 1 Answer Key', 'Practice', '', 0, 0, 'cs312'],
        ['LP Homework 1 Answer Key', 'Practice', '', 0, 0, 'cs312'],
        ['LP Homework 2 Answer Key', 'Practice', '', 0, 0, 'cs312'],
        ['Practice DP Homework 2: Alignment', 'Practice', '', 10, 0, 'cs312'],
        ['Practice DP Homework 3: Knapsack', 'Practice', '', 20, 0, 'cs312'],
        ['Practice DP Homework 4: Matrix Mult/Floyd Warshall', 'Practice', '', 14, 0, 'cs312'],
        ['Practice DVCQ Homework 1: Master Theorem', 'Practice', '', 14, 0, 'cs312'],
        ['Practice DVCQ Homework 2: Convex Hull', 'Practice', '', 10, 0, 'cs312'],
        ['Practice Graph Homework 1: DFS', 'Practice', '', 15, 0, 'cs312'],
        ['Practice Graph Homework 2: DAGs', 'Practice', '', 10, 0, 'cs312'],
        ['Practice Graph Homework 3: Dijkstra', 'Practice', '', 7, 0, 'cs312'],
        ['Practice Graph Homework 4: Bellman-Ford', 'Practice', '', 10, 0, 'cs312'],
        ['Practice Greedy Homework 1: Huffman', 'Practice', '', 10, 0, 'cs312'],
        ['Practice Math Arithmetic Check', 'Practice', '', 0, 0, 'cs312'],
        ['Practice RSA Homework 1: Big O, Fib', 'Practice', '', 10, 0, 'cs312'],
        ['Practice RSA Homework 2: ModExp', 'Practice', '', 10, 0, 'cs312'],
        ['Practice RSA Homework 3: RSA', 'Practice', '', 10, 0, 'cs312'],
        ['RSA Homework 1 Answer Key', 'Practice', '', 0, 0, 'cs312'],
        ['RSA Homework 2 Answer Key', 'Practice', '', 0, 0, 'cs312'],
        ['RSA Homework 3 Answer Key', 'Practice', '', 0, 0, 'cs312'],
        ['Search Homework 1 Answer Key', 'Practice', '', 0, 0, 'cs312'],
        ['Search Homework 3 Answer Key', 'Practice', '', 0, 0, 'cs312'],
        ['Search Homework 4 Answer Key', 'Practice', '', 0, 0, 'cs312'],
        ['Search Homework 5 Answer Key', 'Practice', '', 0, 0, 'cs312']
    ]
    for i, (a, b) in enumerate(zip(all_tasks, test_all_tasks)):
        assert a == b, f"Mismatch at index {i}: {a} != {b}"
    return all_tasks

#cs404
def test_parser_for_learningsuite():
    test_file = "Examples/1_cs404_learningsuite.txt"
    lines = line_getter(test_file)
    task_weights = [("Quizzes", 20), ("Reading Summaries", 4), ("Analyses", 10), ("Group Presentation", 20),("Exams", 45), ("Attendance", 25)]
    web = "learningsuite"
    assignment_page = None
    class_name = "cs312"
    all_tasks = parsers(lines, task_weights, web, assignment_page, class_name)
    test_all_tasks = [

    ]
    for i, (a, b) in enumerate(zip(all_tasks, test_all_tasks)):
        assert a == b, f"Mismatch at index {i}: {a} != {b}"
    return all_tasks