import sys
import part_a

students=part_a.students_dict()
catalog=part_a.catalog_dict()

##roster derse student eklenir
##schedules studenta ders eklenir
def checkid(student):
    #id kontrolü
    students=part_a.students_dict()
    if student in students:
        return True
    return False
def checkcourse(course):
    #course kontrolü var mı yok mu
    catalog=part_a.catalog_dict()
    if course in catalog:
        return True
    return False

def empty_schedules():
    #boş schedule listeli dcitonary
    schedules={}
    students=part_a.students_dict()
    for student in students:
        schedules[student]=[]
    return schedules
def empty_roster():
    roster={}
    catalog=part_a.catalog_dict()
    for course in catalog:
        roster[course]=[]
    return roster

schedules=part_a.schedules
roster=empty_roster()

def checkenrolled(student,course):
    if course in schedules[student]:
        return False
    return True
        
def checkfull(course):
    #kurs dolu mu boş mu bakar
    catalog=part_a.catalog_dict()
    ozellik=catalog[course].split(";")
    kota=ozellik[1]
    if len(roster[course])>=int(kota):
        return False
    return True
        
def add(student,course):
    schedules[student].append(course)
    roster[course].append(student)

def drop(student,course):
    schedules[student].remove(course)
    roster[course].remove(student)

def print_roster(course):# two spaces ver altta
    catalog=part_a.catalog_dict()
    ozellik=catalog[course].split(";")
    kota=ozellik[1]
    print(f"{len(roster[course])}/{int(kota)} enrolled")
    if len(roster[course])!=0:
        for student in roster[course]:
            print(f"  {student}")

def print_schedule(student):
    #!!!!!! bmkdan credit miktarı alıncak
    catalog = part_a.catalog_dict()
    students = part_a.students_dict()
    lessons = schedules.get(student)
    total_credit = 0
    for lesson in lessons:
        credit = catalog.get(lesson)
        credit = credit.split(";")
        credit = int(credit[0])
        total_credit += credit
    derssayı=len(schedules[student])
    print(f"{derssayı} sections, {total_credit} credits")
    if derssayı==0:
        return
    
    sec_hours=[]
    weekdays={"Mon": 1, "Tue": 2, "Wed": 3, "Thu": 4, "Fri": 5, "Sat": 6, "Sun": 7}
    for lesson in schedules[student]:
        x=(catalog[lesson].split(";"))[2]
        x=x.split(",")
        for i in x:
            hour=i.split()
            hour[0]=weekdays[hour[0]]
            hour.append(lesson)
        ## günün sayı karşılığı ama integer!!!
            sec_hours.append(hour)
        # 1, 9:00-10:00, cmpe150
    sıralı=sorted(sec_hours,key=lambda x:(x[0],x[1]))
    terswd={1: "Mon", 2: "Tue", 3: "Wed", 4: "Thu", 5: "Fri", 6: "Sat", 7: "Sun"}   
    for i in sıralı:
        print(f"  {terswd[i[0]]} {i[1]} {i[2]}")

        