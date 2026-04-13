from Parser import parsers
from Priority import priority_sort, priority_tasks_sort
from Display import display
from Parser_learningsuite import line_getter
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

def web_type(file):
    if "canvas" in file.lower():
        web = "canvas"
    elif "learningsuite" in file.lower():
        web = "learningsuite"
    else:
        raise Exception("Error: filename doesn't match: "+file)
    return web

def assignment_page_getter(web, file,class_name):
    if web == "learningsuite":
        file = file.replace("Examples/"+class_name+"/1","Examples/"+class_name+"/2")
        return file
    elif web == "canvas":
        return None
    else:
        raise Exception("Error: filename doesn't match: "+file)

def repeating_tasks():
    repeating_tasks_list = []
    now = datetime.now(ZoneInfo("America/Denver"))
    tasks_photo_ellie = ("daily", ["Photo of tasks","",now,0,0,""])
    update_class_inputs = ("daily", ["Update Input","",now,0,0,""])
    exercise = ("daily", ["Exercise","",now,0,0,""])
    scripture_study = ("daily", ["Scripture Study (10 versus)","",now,0,0,""])
    byu_email = ("daily", ["Byu Email","",now,0,0,""])
    gmail = ("daily", ["Gmail","",now,0,0,""])
    flashcards_cs312 = ("daily", ["flashcards_cs312 (1hr or finish deck)","",now,0,0,""])
    flashcards_cs404 = ("daily", ["flashcards_cs404 (1hr or finish deck)","",now,0,0,""])
    work = ("daily", ["Work","",now,0,0,""])
    journal = ('daily', ["Journal", "", now, 0, 0, ""])
    repeating_tasks_list.append(tasks_photo_ellie)
    repeating_tasks_list.append(update_class_inputs)
    repeating_tasks_list.append(exercise)
    repeating_tasks_list.append(scripture_study)
    repeating_tasks_list.append(byu_email)
    repeating_tasks_list.append(gmail)
    repeating_tasks_list.append(flashcards_cs312)
    repeating_tasks_list.append(flashcards_cs404)
    repeating_tasks_list.append(work)
    repeating_tasks_list.append(journal)
    return repeating_tasks_list

def pop_up_tasks():
    now = datetime.now(ZoneInfo("America/Denver"))
    pop_up_tasks_list = [
        ("sometime today", ["Add prioritize to private github", "", now, 0, 0, ""]),
        ("sometime today", ["Friend a lot of people on facebook/instagram", "", now, 0, 0, ""]),
        ("sometime today", ["Make a post about engagement: with correct QR code", "", now, 0, 0, ""]),
        ("sometime today", ["When are exams for all classes?", "", now, 0, 0, ""]),
        ("sometime today", ["Talk to someone about $7,000 for taking a class while married", "", now, 0, 0, ""]),
        ("sometime today", ["Read through campus plaza housing contract", "", now, 0, 0, ""]),
        ("sometime today", ["Have Chatgpt check cp contract", "", now, 0, 0, ""]),
        ("sometime today", ["Sign cp lease", "", now, 0, 0, ""])
    ]
    return pop_up_tasks_list

def someday_maybe():
    someday = datetime.max.replace(tzinfo=ZoneInfo("America/Denver"))
    someday_tasks = [
        ("someday maybe", ["Text Lucy about future cs classes", "", someday, 0, 0, ""]),
        ("someday maybe", ["Text Sam about future cs classes", "", someday, 0, 0, ""]),
        ("someday maybe", ["Text Danika about future cs classes", "", someday, 0, 0, ""]),
        ("someday maybe", ["Text Kevin about future cs classes", "", someday, 0, 0, ""]),
        ("someday maybe", ["Text CS advisor about future cs classes", "", someday, 0, 0, ""]),
        ("someday maybe", ["find/create autopay for tithing", "", someday, 0, 0, ""]),
        ("someday maybe", ["find/create budgeting system", "", someday, 0, 0, ""]),
        ("someday maybe", ["write an algorithm that will calculate all the best ways to finish by graduation", "", someday, 0, 0, ""]),
        ("someday maybe", ["create a scraper/copy and paste rate my professor teachers rankings", "", someday, 0, 0, ""]),
        ("someday maybe", ["are the new cs classes in byu inbox relevant to future schedule?", "", someday, 0, 0, ""]),
        ("someday maybe", ["Information for class schedule maker: (https://catalog.byu.edu/programs/34712) ", "", someday, 0, 0, ""]),
        ("someday maybe", ["setup a time to do a tour for Legend Real Estate Manager house (does mom know the people?)", "", someday, 0, 0, ""]),
        ("someday maybe", ["copy the text version of the algorithms from chatgpt into anki", "", someday, 0, 0, ""]),
    ]
    return someday_tasks

if __name__ == "__main__":
    class_input_files = {
        "cs312" : "Examples/cs312/cs312_canvas_apr11.txt",
        "phil211" : "Examples/phil211/phil211_canvas_apr11.txt",
        "cs404" : "Examples/cs404/1_cs404_learningsuite_apr11.txt",
        "hist205" : "Examples/hist205/1_hist205_learningsuite_apr11.txt"
    }
    #removed for now
    #"cs324" : "Examples/1_cs324_learningsuite.txt",
    class_task_weights = {
        "cs312" : [("Projects", 45), ("Midterm", 30), ("Final", 15), ("Homework Assignments", 10), ("Assignments", 0), ("Practice", 0)],
        "phil211" : [("Lectures", 1), ("In class Assignments", 1), ("Quizzes", 1), ("Assignments", 1)],
        "cs404" : [("Quizzes", 20), ("Reading Summaries", 4), ("Analyses", 10), ("Group Presentation", 20), ("Exams", 45),("Attendance/Participation", 25)],
        "hist205" : [("Assignments", 100)]
    }
    #removed for now
    #"cs324" : [("Homework", 25), ("Labs", 35), ("Reading Quizzes", 5), ("Exams", 35), ("Extra Credit", 1.5)],

    all_priority_lists = []
    for class_name in class_input_files:
        file = class_input_files[class_name]
        task_weights = class_task_weights[class_name]
        lines = line_getter(file)
        web = web_type(file)
        assignment_page = assignment_page_getter(web, file, class_name)
        all_tasks = parsers(lines, task_weights, web, assignment_page, class_name)
        priority_list = priority_sort(all_tasks, web)
        all_priority_lists.extend(priority_list)
        #Temporary Removed: For color priority
        #all_priority_lists.sort(key=lambda x: x[0], reverse=True)
    repeating_task_list = repeating_tasks()
    pop_up_task_list = pop_up_tasks()
    someday_maybe_list = someday_maybe()
    all_priority_lists.extend(repeating_task_list)
    all_priority_lists.extend(pop_up_task_list)
    all_priority_lists.extend(someday_maybe_list)
    all_priority_lists_sorted = priority_tasks_sort(all_priority_lists)

    display(all_priority_lists_sorted)

