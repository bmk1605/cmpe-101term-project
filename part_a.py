with open ("catalog.txt") as f:
    catalog_lines = f.read().splitlines()

l = len(catalog_lines)
            
catalog = {} #keyleri "ders section adları", valueleri
             #sırasıyla ";" ile ayrılmış o dersin "credits;
             #quota;hours;prerequisites" değerleri. aşağıdaki
             #for döngüsü ile oluşturuldu

for i in range(0,l) :
    section = catalog_lines[i]
    for j in range(0,len(section)):
        if section[j]==";":
            catalog[section[:j]] = section[j+1:]
            break
    