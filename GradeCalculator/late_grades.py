from datetime import timedelta
import math

from To_do_list.utils.Datetime_helper import get_now


def max_late_pts_possible_cs180(due_dt, group, pts_possible):
    late_work_not_accepted_groups = [
        "module quizzes",
        "online midterm",
        "semester project",
        "individual online final"
    ]
    if late_work_does_not_apply(late_work_not_accepted_groups, group) and (due_dt.date() > get_now().date()):
        return 0
    days_past = (get_now() - due_dt).days
    max_loss = max_late_loss(50, days_past, 10)
    max_pts = pts_possible - (max_loss * pts_possible)
    return max_pts

def max_late_pts_possible_cs340(due_dt, group, pts_possible):
    late_work_not_accepted_groups = [
        "Quizzes"
    ]
    if (late_work_does_not_apply(late_work_not_accepted_groups, group) and (due_dt.date() > get_now().date())):
        return 0
    days_past = school_days_passed(due_dt)
    max_loss = max_late_loss(50, days_past, 10)
    return pts_possible - (max_loss * pts_possible)


def max_late_pts_possible_cs324(overall_class_grade):
    grace = 4.5
    late = 6
    reduction = math.floor(grace - late)
    reduce_range_and_grade_percent = {
        (-1,-5) : .02,
        (-6,-10) : .04,
        (-11,-15) : .06,
        (-15, -20) : .08,
        (-20, -100) : .10,
    }
    for reduce_range, grade_percent in reduce_range_and_grade_percent.items():
        upper,lower = reduce_range
        if upper >= reduction >= lower:
            overall_class_grade = grade_percent * overall_class_grade
    return overall_class_grade

def max_late_loss(max_percent_loss, days_past, daily_loss):
    percent_loss = days_past * daily_loss
    if percent_loss >= max_percent_loss:
        percent_loss = max_percent_loss
    return (percent_loss * .01)
def late_work_does_not_apply(late_work_not_accepted_groups, group):
    for no_late_work_group in late_work_not_accepted_groups:
        if no_late_work_group == group:
            return True
    return False
def school_days_passed(due_dt):
    days = 0
    now_date = get_now().date()
    due_date = due_dt.date()
    while now_date > due_date:
        if due_date.weekday() < 5:
            days += 1
        due_date += timedelta(days=1)
    return days

