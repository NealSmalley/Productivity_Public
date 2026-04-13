import requests
from icalendar import Calendar
from datetime import datetime, date


def print_todays_events(ical_url, class_type):
    #geting the calendar
    try:
        response = requests.get(ical_url, timeout=15)
        response.raise_for_status()
    except requests.RequestException as e:
        print("Error fetching calendar:", e)
        return

    cal = Calendar.from_ical(response.text)

    today = date.today()
    events_today = []
    #looks through all calendar components for events
    for component in cal.walk():
        if component.name == "VEVENT":
            start = component.get("dtstart")
            end = component.get("dtend")
            if not start:
                continue
            start_date = start.dt
            end_date = end.dt if end else start.dt

            # Convert datetime → date if necessary
            start_day = datetime_to_date(start_date)
            end_day = datetime_to_date(end_date)

            # Check if event occurs today
            if start_day <= today <= end_day:
                summary = str(component.get("summary", "No Title"))
                location = str(component.get("location", ""))
                class_type = phil211_vs_cs312(class_type, summary)
                events_today.append((start_date, summary, location))

    events_today.sort(key=lambda x: x[0])

    if not events_today:
    #     print("No events today.")
         return []

    #print("Events Today:\n")
    tasks_list = []
    for start, summary, location in events_today:

        if isinstance(start, datetime):
            time_str = start.strftime("%I:%M %p")
        else:
            time_str = "All Day"
        print(f"{class_type}{summary}")
        clear_task = f"{class_type}{summary}"
        tasks_list.append(clear_task)
        # if location:
        #     print(f"      Location: {location}")
        # print()
    return tasks_list

def phil211_vs_cs312(class_type, summary):
    if class_type == "CS 312 or PHIL 211: ":
        if "[PHIL 211-003]" in summary:
            class_type = "PHIL 211: "
        else:
            class_type = "CS 312: "
    return class_type

def datetime_to_date(spec_date):
    if isinstance(spec_date, datetime):
        spec_day = spec_date.date()
    else:
        spec_day = spec_date
    return spec_day

def inputs():
    CS324_URL = "https://learningsuite.byu.edu/iCalFeed/ical.php?courseID=JDzSXDTatsEl"
    CS404_URL = "https://learningsuite.byu.edu/iCalFeed/ical.php?courseID=36Pmy5md1VpW"
    HIST205_URL = "https://learningsuite.byu.edu/iCalFeed/ical.php?courseID=hAudPSH5_GxJ"
    CS312_PHIL211_URL = "https://byu.instructure.com/feeds/calendars/user_Rcm61XOc4cNHBRU9Qxm28aIH0VKmbjnmW6hcFeBi.ics"

    cs324_tasks = print_todays_events(CS324_URL, "CS 324: ")
    cs404_tasks = print_todays_events(CS404_URL, "CS 404: ")
    hist205_tasks = print_todays_events(HIST205_URL, "HIST 205: ")
    cs312_phil211_tasks = print_todays_events(CS312_PHIL211_URL, "CS 312 or PHIL 211: ")
    combine_tasks = cs324_tasks + cs404_tasks + hist205_tasks + cs312_phil211_tasks
    return combine_tasks





if __name__ == "__main__":
    inputs()