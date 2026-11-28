

#new class: class_name, class_type
#creates one file for canvas and two files for learningsuite
#   then adds today's date to the file name

def get_class_info():
    class_info = {
        "cs324": ["learningsuite", "sep4", "2026"],
        "cs180": ["canvas", "sep4", "2026"],
        "cs340": ["canvas","sep3","2026"],
        "cs393": ["canvas", "sep4", "2026"],
        "cs312": ["canvas","apr14","2026"],
        "phil211": ["canvas","apr14","2026"],
        "cs404": ["learningsuite","apr14","2026"],
        "hist205": ["learningsuite","apr14","2026"],
        "swell102": ["canvas","jun30","2026"],
    }
    return class_info

def make_file_link(name, ls_num, type, date):
    return "Examples/"+name+"/"+ls_num+name+"_"+type+"_"+date+".txt"

def get_class_file_paths():
    class_info = get_class_info()
    class_links = {}
    for name, values in class_info.items():
        class_type, date, yr = values
        if class_type == "learningsuite":
            link = make_file_link(name, "1_", class_type, date)
        elif class_type == "canvas":
            link = make_file_link(name, "", class_type, date)
        else:
            raise Exception(f"class type not recognized: {class_type}")
        class_links[name] = link
    return class_links



def get_class_yrs():
    class_yrs = {
        "cs312": "2026",
        "phil211": "2026",
        "cs404": "2026",
        "hist205": "2026",
        "swell102": "2026",
    }
    return class_yrs