def catalog_dict():
    with open ("catalog.txt") as f:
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
    with open ("students.txt") as f:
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
        

#def same_course(studentID,lecture): #Bunla completed'in farkı ne lan
    #students = students_dict()
    #k = students.get(studentID)
    #k = k.split(";")
    #k = k[0]
    #count = 0
    #for i in range(0,len(lecture)):
        #if lecture[i]==".":
            #break
        #count +=1
    #lecture = lecture[:count]
    #for taken_lesson in k:
        #count = 0
        #for i in range(0,len(taken_lesson)):
            #if taken_lesson[i]==".":
                #break
            #count += 1
        #taken_lesson = taken_lesson[:count]
    #if lecture in k:
        #return False
    #return True
        
    
def completed(studentID,lecture): ###STUDENTID'Yİ TIRNAK İÇERİSİNDE
                                  ###(STR) OLARAK GİR
                                  ###Ders önceden tamamlandıysa false returnler
    students = students_dict()
    k = students.get(studentID)
    k = k.split(";")
    count = 0
    for i in range(0,len(lecture)):
        if lecture[i]==".":
            break
        count +=1
    lecture = lecture[:count]
    completed_courses = k[0]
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
    

#def conflict(student):
    
    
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
    credit_limit = students.get(studentID)
    credit_limit = credit_limit.split(";")
    credit_limit = int(credit_limit[1])
    lectures_credit = catalog.get(lecture)
    lectures_credit = lectures_credit.split(";")
    lectures_credit = int(lectures_credit[1])
    if lectures_credit + total_credit > credit_limit:
        return False
    return True