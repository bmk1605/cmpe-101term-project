students=students_dict()
catalog=catalog_dict()
##roster derse student eklenir
##schedule studenta ders eklenir
def checkid(student):
    #id kontrolü
    students=students_dict()
    if student in students:
        return True
    return False
def checkcourse(course):
    #course kontrolü var mı yok mu
    catalog=catalog_dict()
    if course in catalog:
        return True
    return False

def empty_schedules():
    #boş schedule listeli dcitonary
    schedules={}
    students=students_dict()
    for student in students:
        schedules[student]=[]
    return schedules
def empty_roster():
    roster={}
    catalog=catalog_dict()
    for course in catalog:
        roster[course]=[]
    return roster

def checkenrolled(student,course):#kayıtlıysa true
    checklist={}
    y=course.split(".")
    course=y[0]
    #scheduledaki sectionlı dersleri alıp düz sadece dersli yapar sonra kontrol eder
    #cmpe101.01 ==> cmpe101,01
    for section in schedules[student]:
        x=section.split(".")
        checklist.add(x[0])
    if course in checklist:
        return True
    return False
        
def checkfull(course):
    #kurs dolu mu boş mu bakar
    catalog=catalog_dict()
    ozellik=catalog[course].split(";")
    kota=ozellik[1]
    if len(roster[course])==int(kota):
        return True
    return False
        
        
        
        
        
        