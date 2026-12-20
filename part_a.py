import sys

def catalog_dict():
    with open(sys.argv[1]) as f:
        catalog_lines = f.read().splitlines()
                
    catalog = {} #keyleri "ders section adları", valueleri
                 #sırasıyla ";" ile ayrılmış o dersin "credits;
                 #quota;hours;prerequisites" değerleri. aşağıdaki
                 #for döngüsü ile oluşturuldu

    for i in range(0,len(catalog_lines)) :
        section = catalog_lines[i]
        for j in range(0,len(section)):
            if section[j]==";":
                catalog[section[:j]] = section[j+1:]
                break
    return catalog

def students_dict():    
    with open(sys.argv[2]) as f:
        students_lines = f.read().splitlines()
 
    students = {} #keyleri "student id'ler" (int değil STR!!) valueleri sırasıyla
                  # ";" ile ayrılmış "completed_courses;max_credits"
                  #değerleri. aşağıdaki for döngüsü ile oluşturuldu

    for i in range(0,len(students_lines)):
        student = students_lines[i]
        for j in range(0,len(student)):
            if student[j]==";":
                students[student[:j]] = student[j+1:]
                break
    return students
        
def empty_schedules():
    #boş schedule listeli dcitonary
    schedules={}
    students=students_dict()
    for student in students:
        schedules[student]=[]
    return schedules


schedules=empty_schedules()

def same_course(studentID,lecture): #aynı dersin farklı sectionuna kaydolmaya çalışınca false
    checklist=[]
    enrolled_courses = schedules.get(studentID)
    for course in enrolled_courses:
        course = course.split(".")
        course = course[0]
        checklist.append(course)
    lecture = lecture.split(".")
    lecture = lecture[0]
    if lecture in checklist:
        return False
    return True
    
def completed(studentID,lecture): ###STUDENTID'Yİ TIRNAK İÇERİSİNDE
                                  ###(STR) OLARAK GİR. Ders önceden tamamlandıysa false returnler
    students = students_dict()
    k = students.get(studentID)
    k = k.split(";")
    count = 0
    for i in range(0,len(lecture)):
        if lecture[i]==".":
            break
        count +=1
    lecture = lecture[:count]
    completed_courses = k[0].split(",")
    if lecture in completed_courses:
        return False
    return True   

def prereq(studentID,lecture):  #STUDENTID TIRNAK İÇERİSİNDE GİRİLECEK!
                                #Öğrenci önkoşulları tamamlamadısya false returnler
    catalog = catalog_dict()
    students = students_dict()
    k = catalog.get(lecture)
    k = k.split(";")
    pre = k[3]
    if pre=="-":
        return True
    pre = pre.split(",")
    comp = students.get(studentID)
    comp = comp.split(";")
    completed_courses = comp[0]
    if completed_courses=="-":
        return False
    completed_courses = completed_courses.split(",")
    if set(pre) <= set(completed_courses):
        return True
    return False
    
def conflict(studentID,lecture):###conflict varsa false
#     catalog = catalog_dict()
#     students = students_dict()
#     for i in schedules[studentID]:
#         hours=catalog[i][2].split(",")
#         for k in range(0,len(hours)):
#             hours[k]=hours[k].split()
#             for i in hours[k][1]:
#                 if i.isdigit:
                    

    catalog = catalog_dict()
    lessons = schedules.get(studentID)
    program = []
    for lesson in lessons:
        hours = catalog.get(lesson)
        hours = hours.split(";")
        hours = hours[2]
        hours = hours.split(",")
        for hour in hours:
            program.append(hour)
    lecture = catalog.get(lecture)
    lecture = lecture.split(";")
    lecture_hours = lecture[2]
    lecture_hours = lecture_hours.split(",")
    if len(hour_organiser(program) & hour_organiser(lecture_hours)) > 0:
        return False
    return True
    ####önceden alınan kursların saatleri "program", alınmak istenen
    ####dersin saatleri ise "lecture_hours" listesinde toplandı
    
def hour_organiser(liste): ####conflict için yardımcı fonksiyon
    saatler = set()
    for saat in liste:
        start = int(saat[4:6]+saat[7:9])
        end = int(saat[10:12]+saat[13:15])
        for i in range(start,end):
            saatler.add(saat[0:3] + str(i))
    return saatler
         
def credit_limit(studentID,lecture):  #kredi limiti aşılırsa false returnler
    catalog = catalog_dict()
    students = students_dict()
    lessons = schedules.get(studentID)
    total_credit = 0
    for lesson in lessons:
        credit = catalog.get(lesson)
        credit = credit.split(";")
        credit = int(credit[0])
        total_credit += credit
    limit = students.get(studentID)
    limit = limit.split(";")
    limit = int(limit[1])
    lectures_credit = catalog.get(lecture)
    lectures_credit = lectures_credit.split(";")
    lectures_credit = int(lectures_credit[0])
    if lectures_credit + total_credit > limit:
        return False
    return True
