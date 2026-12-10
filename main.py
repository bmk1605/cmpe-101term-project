import sys
import part_a
import metehan

schedules=part_a.schedules
roster=metehan.roster
def add_check(student,course):
    if not metehan.checkid(student):
        return ("REJECT UNKNOWN_STUDENT")
    elif not metehan.checkcourse(course):
        return ("REJECT UNKNOWN_SECTION")
    elif not metehan.checkenrolled(student,course):
        return ("REJECT ALREADY_ENROLLED")
    elif not part_a.same_course(student,course):
        return ("REJECT SAME_COURSE")
    elif not part_a.completed(student,course):
        return ("REJECT COMPLETED")
    elif not part_a.prereq(student,course):
        return ("REJECT PREREQ")
    elif not part_a.conflict(student,course):
        return ("REJECT CONFLICT")
    elif not part_a.credit_limit(student,course):
        return ("REJECT CREDIT_LIMIT")
    elif not metehan.checkfull(course):
        return ("REJECT FULL")
    return ("OK")

def drop_check(student,course):
    if not metehan.checkid(student):
        return ("REJECT UNKNOWN_STUDENT")
    elif not metehan.checkcourse(course):
        return ("REJECT UNKNOWN_SECTION")
    elif  metehan.checkenrolled(student,course):
        return ("REJECT NOT_ENROLLED")
    return ("OK")

with open(sys.argv[3]) as c:
    for line in c:
        checklist=line.split()
        check=checklist[0]
        student=checklist[1]
        print(checklist)
        if check=="ADD":
            course=checklist[2]
            if add_check(student,course)=="OK":
                metehan.add(student,course)
                #print(roster,metehan.checkfull(course))
                print("OK")
            else:
                print(add_check(student,course))
                
        elif check=="DROP":
            course=checklist[2]
            if drop_check(student,course)=="OK":
                metehan.drop(student,course)
                print("OK")
            else:
                print(drop_check(student,course))
        elif check=="ROSTER":
            if metehan.checkcourse(course):
               metehan.print_roster(course)
            else:
                print("REJECT UNKNOWN_SECTION")
        elif check=="SCHEDULE":
            if metehan.checkid(student):
                metehan.print_schedule(student)
            else:
                print("REJECT UNKNOWN_STUDENT")
