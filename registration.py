from course import models
from student import models

def register(student, course, catalog) -> tuple[bool, str]:   # (success, message)
{
    if course in catalog:
        return LookupError "Course doesn't exist"
    

    
    
}
def drop(student, course) -> tuple[bool, str]:
def has_prereqs(student, course) -> bool:
    

def to_minute(time_str):
    hours, minutes = time_str.split(":")
    return int(hours) * 60 + int(minutes)


def schedule_conflict(course_a, course_b) -> bool:
    a_day = course_a.schedule["day"]
    a_start = to_minutes(course_a.schedule["start"])
    a_end = to_minutes(course_a.schedule["end"])

    b_day = course_b.schedule["day"]
    b_start = to_minutes(course_b.schedule["start"])
    b_end = to_minutes(course_b.schedule["end"])

    if a_day == b_day:
        if a_start < b_end and b_start < a_end:
            return True
        else:
            return False
    else:
        return False


