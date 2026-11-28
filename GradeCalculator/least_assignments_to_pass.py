def less_assignments_path():
    assignment_dict = create_dictionary()

    minimum_assignments_to_pass(
        assignment_dict,
        passing_grade=70
    )    

def calculate_projected_grade(assignment_dict, selected_scores, weights):
    total_groups = {}

    half_credit_assignments = {
        "Project Milestone 2 Part B - Remove Code Duplication",
        "Project Milestone 2 Part C - Documents",
    }

    for name, values in assignment_dict.items():
        group, earned, possible, due = values

        if group not in total_groups:
            total_groups[group] = [0.0, 0.0]

        total_groups[group][1] += possible

        if earned is not None:
            projected_earned = earned
        elif name in selected_scores:
            if name in half_credit_assignments:
                projected_earned = possible * 0.50
            else:
                projected_earned = possible * selected_scores[name]
        else:
            projected_earned = 0.0

        total_groups[group][0] += projected_earned

    final_grade = 0.0

    for group, (earned, possible) in total_groups.items():
        if possible == 0 or group not in weights:
            continue

        final_grade += (earned / possible) * float(weights[group])

    return final_grade

def minimum_assignments_to_pass(assignment_dict, passing_grade=60):
    weights = get_weights()

    # Only assignments not yet graded are candidates.
    candidates = [
        name
        for name, values in assignment_dict.items()
        if values[1] is None
    ]

    # Check whether you already pass without completing more assignments.
    if calculate_projected_grade(
        assignment_dict, set(), weights
    ) >= passing_grade:
        print("You can pass with 0 additional assignments.")
        return []

    # Try every combination, starting with the fewest assignments.
    for number_to_complete in range(1, len(candidates) + 1):
        for combo in combinations(candidates, number_to_complete):
            selected_scores = {
                name: 1.0 for name in combo
            }

            grade = calculate_projected_grade(
                assignment_dict, selected_scores, weights
            )

            if grade >= passing_grade:
                print("Minimum assignments:", number_to_complete)
                print("Assignments to complete:")

                for name in combo:
                    print(f"  - {name}")

                print(f"Projected final grade: {grade:.2f}%")
                return list(combo)

    print("Passing grade is not achievable with the available assignments.")
    return None


