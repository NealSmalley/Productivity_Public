from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

def removed_tasks():
    removed_task_cs312 = ["Search Homework 3 Written: NP-Hard"]
    removed_task_phil211 = [
        "Lecture: Allan Young and PTSD",
        "Lecture: Lee Smolin and the Trouble with Physics",
        "Lecture: Exploding the Gene Myth and Ruth Hubbard",
        "Lecture: Empty"
    ]
    removed_task_cs324 = []
    removed_task_cs404 = []
    removed_task_hist205 = []
    return removed_task_cs312+removed_task_phil211+removed_task_cs324+removed_task_cs404+removed_task_hist205

def completed_tasks():
    complete_cs312 = ["HW 0 Part 1: Syllabus Quiz",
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
                      "Project SCC",
                      "Graph Homework 4: Bellman-Ford",
                      "Project Dijkstras",
                      "Project Dijkstras Requirements Quiz",
                      "Project Convex Hull",
                      "DP Homework 2: Alignment",
                      "DP Homework 3: Knapsack",
                      "Project Alignment",
                      "Project Alignment Requirements Quiz",
                      "DP Homework 4: Matrix Mult/Floyd Warshall",
                      "Search HW 1: NP",
                      "Midterm 1",
                      "Project LeetCode",
                      "Search HW 4 Part 2: TSP Branch and Bound",
                      "Search Homework 4 Written: Set Cover",
                      "Search HW 4 Part 1: Matrix Reduction",
                      "Project Backtracking",
                      "Project LeetCode Requirements Quiz",
                      "Project Backtracking Requirements Quiz",
                      "Search Homework 5 Written: Local Search",
                      "LP Homework 1: LP Problems",
                      "Project Branch and Bound Requirements Quiz"
                      ]
    complete_phil211 = [
        "Lecture: Karl Popper and Logical Positivism",
        "Lecture: Thomas Kuhn and Lorraine Daston",
        "In Class Discussion: The Organization of Science",
        "Quiz: The Organization of Science",
        "Assignment: The Organization of Science",
        "Lecture: Peter Harrison and the Origins of Science through Religion",
        "Lecture: Plantinga, Science, and Religion",
        "Assignment: Science and Religion",
        "In Class Discussion: Science and Religion",
        "Quiz: Science and Religion",
        "Lecture: Popular Science and Phrenology",
        "Lecture: Bruno Latour, Science in Action",
        "Assignment: Popular Science",
        "In Class Discussion: Popular Science",
        "Quiz: Popular Science",
        "Lecture: Heidegger and Technology",
        "Lecture: Infocracy and Byung-Chul Han",
        "Assignment: Science and Technology",
        "In Class Discussion: Science and Technology",
        "Quiz: Science and Technology",
        "Lecture: Three Experiments: Determinism",
        "Lecture: Richard Lewontin and Ideology",
        "Assignment: Biology and Ideology",
        "In Class Discussion: Biology and Ideology",
        "Quiz: Biology and Ideology",
        "Lecture: Bruno Latour and Disease",
        "Lecture: Organ Transplants, Menopause and Margaret Lock",
        "Midterm",
        "Quiz: Science and Medicine",
        "Quiz: Science and War",
        "Quiz Science and Gender",
        "In Class Discussion: Science and War",
        "Assignment: Science and War",
        "Lecture: The Theater of Operations",
        "Lecture: Karen Barad"
    ]
    complete_cs324 = [
        "HW 1 - Setup and Intro",
        "HW 2 - BYU Bandit",
        "HW 3 - fork/exec",
        "HW 4 - Signals",
        "Shell Lab 1 - Pipelines and Redirection",
        "Shell Lab 2 - Signals and Job Control",
        "Reading Quiz 1",
        "Reading Quiz 2",
        "Reading Quiz 3",
        "Reading Quiz 4",
        "Reading Quiz 5",
        "Reading Quiz 7",
        "Reading Quiz 8",
        "Reading Quiz 9",
        "Reading Quiz 10",
        "Midterm 1",
        "Disconnect Challenge (Extra Credit)",
        "Disconnect Report 1 (Extra Credit)",
        "Disconnect Report 2 (Extra Credit)",
        "Disconnect Report 3 (Extra Credit)",
        "Disconnect Report 4 (Extra Credit)",
        "Disconnect Report 6 (Extra Credit)",
        "Disconnect Report 7 (Extra Credit)",
        "Disconnect Report 8 (Extra Credit)",
        "Disconnect Report 9 (Extra Credit)",
        "Midterm 2",
    ]
    complete_cs404 = [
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
        "Exam I",
        "Attendance"
    ]
    complete_hist205 = [
        "Student Introduction Video",
        "In Class - Document Facts Worksheet",
        "FS Memory # 1- Story",
        "FS Memory # 2- Audio",
        "In Class - Website Worksheet",
        "Check List & Research Proposal",
        "Aims In My Ancestry",
        "Library Resource Assignment",
        "FH Interview",
        "FH Workshop 1 & 2",
        "Research Consultation",
        "FS Get Involved- Complete During Class",
        "FGR with 2 Original Source Documents Events and Research Log",
        "Final Research Project",
        "Biography Draft Peer Review (Hard copy)",
        "Extra Credit- Final Research Project (Extra Credit)",
        "Extra Credit-DNA -In Class Worksheet (Extra Credit)",
        "FH Presentation"
    ]

    return complete_cs312+complete_phil211+complete_cs324+complete_cs404+complete_hist205

def did_not_do():
    did_not_do_cs312 = ["Graph Homework 3: Dijkstra",
                        "Project SCC Requirements Quiz",
                        "DVCQ Homework 1: Master Theorem",
                        "DVCQ Homework 2: Convex Hull",
                        "Greedy Homework 1: Huffman",
                        "DP Homework 1 Written",
                        "Project Convex Hull Requirements Quiz"
                        ]
    did_not_do_phil211 = [
        "Cancelled!!! Holiday. Lecture: Leviathan and the Air Pump",
        "Lecture: Beck and Latour, the Modern?",
        "Assignment: Science and Medicine",
        "In Class Discussion: Science and Medicine",
        "Lecture: Eichmann in Jerusalem"
    ]
    did_not_do_cs324 = ["Reading Quiz 6", "Disconnect Report 5 (Extra Credit)"]
    did_not_do_cs404 = [
        "Quiz 1: The Golden Rule",
    ]
    did_not_do_hist205 = [
        "Extra Credit- Attend Rootstech (Extra Credit)",
        "Extra Credit- Talk to Dr. Harris about FH Major/Minor (Extra Credit)"
        ]
    return did_not_do_cs312+did_not_do_phil211+did_not_do_cs324+did_not_do_cs404+did_not_do_hist205

def match_found(task, omit_list):
    match = False
    for complete in omit_list:
        if task[1][0] == complete:
            match = True
    return match

def ignored_task():
    #currently doesn't include cs324
    removed_list = removed_tasks()
    completed_list = completed_tasks()
    did_not_do_list = did_not_do()
    return removed_list + completed_list + did_not_do_list

def daily_match(task):
    daily_completed = [
        ["Byu Email",datetime(2026, 4, 7, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Journal", datetime(2026, 4, 7, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Byu Email", datetime(2026, 4, 8, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Gmail", datetime(2026, 4, 8, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Exercise", datetime(2026, 4, 8, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["flashcards_cs312", datetime(2026, 4, 8, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["flashcards_cs404", datetime(2026, 4, 8, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Work", datetime(2026, 4, 8, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Journal", datetime(2026, 4, 8, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Exercise", datetime(2026, 4, 9, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Byu Email", datetime(2026, 4, 9, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Gmail", datetime(2026, 4, 9, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Update Input", datetime(2026, 4, 9, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["flashcards_cs312", datetime(2026, 4, 9, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["flashcards_cs404", datetime(2026, 4, 9, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Journal", datetime(2026, 4, 9, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Update Input", datetime(2026, 4, 10, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Byu Email", datetime(2026, 4, 10, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Gmail", datetime(2026, 4, 10, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Exercise", datetime(2026, 4, 10, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["flashcards_cs312 (1hr or finish deck)", datetime(2026, 4, 10, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["flashcards_cs404 (1hr or finish deck)", datetime(2026, 4, 10, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Work", datetime(2026, 4, 10, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Journal", datetime(2026, 4, 10, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Photo of tasks", datetime(2026, 4, 11, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Update Input", datetime(2026, 4, 11, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Exercise", datetime(2026, 4, 11, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Scripture Study (10 versus)", datetime(2026, 4, 11, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Byu Email", datetime(2026, 4, 11, 23, 17, 29, 670062,tzinfo=ZoneInfo(key='America/Denver'))],
        ["Gmail", datetime(2026, 4, 11, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["flashcards_cs312 (1hr or finish deck)", datetime(2026, 4, 11, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["flashcards_cs404 (1hr or finish deck)", datetime(2026, 4, 11, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Photo of tasks", datetime(2026, 4, 12, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Update Input", datetime(2026, 4, 12, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Exercise", datetime(2026, 4, 12, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Scripture Study (10 versus)", datetime(2026, 4, 12, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Byu Email", datetime(2026, 4, 12, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["Gmail", datetime(2026, 4, 12, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["flashcards_cs312 (1hr or finish deck)", datetime(2026, 4, 12, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],
        ["flashcards_cs404 (1hr or finish deck)", datetime(2026, 4, 12, 23, 17, 29, 670062, tzinfo=ZoneInfo(key='America/Denver'))],

    ]
    for completed_task in daily_completed:
            if (task[1][0] == completed_task[0]) and (task[1][2].date() == completed_task[1].date()):
                return True
    return False

def too_early(task):
    if task[1][0] == "Journal" or task[1][0] == "Work":
        if task[1][2].hour <= 20:
            return True
        else:
            return False
    elif task[1][0] == "Exercise":
        if task[1][2].hour <= 6:
            return True
        else:
            return False

def micro_tasks(project_name):
    micro_tasks_list = []
    baseline = ("micro_task", ["Baseline",project_name])
    core =  ("micro_task", ["Core",project_name])
    stretch1 = ("micro_task", ["Stretch1",project_name])
    stretch2 = ("micro_task", ["Stretch2",project_name])
    micro_tasks_list.append(baseline)
    micro_tasks_list.append(core)
    micro_tasks_list.append(stretch1)
    micro_tasks_list.append(stretch2)
    return micro_tasks_list

def print_micro_tasks(micro_tasks_list):
    for micro_task in micro_tasks_list:
        print("\t"+str(micro_task))

def print_color(color,reset,task,first_task):
    print(f"{color}{task}{reset}")
    first_task += 1
    if task[1][1] == "Projects" and first_task == 1:
        project_name = task[1][0]
        micro_task_list = micro_tasks(project_name)
        new_micro_task_list = match_micro_task(micro_task_list)
        print_micro_tasks(new_micro_task_list)

def match_micro_task(micro_task_list):
    complete_micro_task_list = [
        ('micro_task', ['Baseline', "Project Branch and Bound"])
    ]
    new_micro_task_list = []
    for task in micro_task_list:
        if task not in complete_micro_task_list:
            new_micro_task_list.append(task)
    return new_micro_task_list

def display(combo_list):
    ignore_list = ignored_task()
    first_task = 0
    for task in combo_list:
        if match_found(task, ignore_list) or "Practice" in task[1][1]:
            continue
        elif task[0] == "today":
            print_color("\033[92m","\033[0m",task,first_task)
        elif task[0] == "complete drop tomorrow":
            print_color("\033[91m", "\033[0m", task, first_task)
        elif task[0] == "daily":
            if daily_match(task):
                continue
            elif too_early(task):
                continue
            else:
                print_color("\033[92m", "\033[0m", task, first_task)
        elif task[0] == "late":
            print_color("\033[96m", "\033[0m", task, first_task)
        elif task[0] == "sometime today":
            print_color("\033[96m", "\033[0m", task, first_task)
        elif task[0] == "tomorrow":
            print_color("\033[93m", "\033[0m", task, first_task)
        elif task[0] == "2 days":
            print_color("\033[36m", "\033[0m", task, first_task)
        elif task[0] == "3 days":
            print_color("\033[94m", "\033[0m", task, first_task)
        elif task[0] == "future":
            print_color("\033[34m", "\033[0m", task, first_task)
        elif task[0] == "someday maybe":
            print_color("\033[34m", "\033[0m", task, first_task)


        # elif (task[0] == float('inf')):
        #     print(f"\033[91m{task}\033[0m")
        # elif (task[0] == 0):
        #     continue
        # elif ("Project Backtracking" == task[1][0]):
        #     print(f"\033[93m{task}\033[0m")
        #     print("\t write pseudocode")
        #     print("\t check pseudocode with chat")
        # elif time_comparison(task[1][2]) == "late":
        #     print(f"\033[93m{task}\033[0m")
        # elif ("Midterm" in task[1][0]) and (task[0] > 0):
        #     print(task)
        #     # print("\tDo practice midterm")
        #     # print("\t Make a list of all concepts mentioned in class")
        #     # print("\t Make a big mind map with all concepts from memory")
        #     # print("\t Identify holes in knowledge")
        #     # print("\t answer what? why? and how? for each concept")
        #     # print("\t have chatgpt make a practice test based on concepts")
        #     # print("\t redue homework assignments")
        # elif ("Final Exam" == task[1][0]):
        #     print(task)
        #     print("\t make sure all slides are updated")
        #     print("\t practice all flashcards")
        # else:
        #     print(task)