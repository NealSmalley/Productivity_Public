import re

def create_dictionary():
    assignment_dict = {}
    pattern = r"^(.*?)\s*\|\s*Group:\s*(.*?)\s*\|\s*Earned:\s*(\d+(?:\.\d+)?)\s*\|\s*Possible:\s*(\d+(?:\.\d+)?)"
    file_path = "/Users/nealsmalley/Desktop/Productivity/GradeCalculator/current_grades/cs340_oct15.txt"
    with open(file_path, "r") as file:
        lines = file.readlines()
    for line in lines:
        match = re.search(pattern, line.strip())
        if match:
            assignment_name = match.group(1).strip()
            group = match.group(2).strip()
            points_earned = float(match.group(3))
            possible_points = float(match.group(4))
            assignment_dict[assignment_name] = [group, points_earned, possible_points]


            print("Assignment:", assignment_name)
            print("Group:", group)
            print("Points earned:", points_earned)
            print("Possible points:", possible_points)

# def test_check_num_of_assignments():
#     file_path = "/GradeCalculator/current_grades/cs340_oct15.txt"
#     with open(file_path, "r") as file:
#         lines = file.readlines()
#     for line in lines:
#         match = re.search(pattern, line.strip())
#         if match:
#             assignment_name = match.group(1).strip()
#             points_earned = float(match.group(2))
#             possible_points = float(match.group(3))

if __name__ == "__main__":
    create_dictionary()