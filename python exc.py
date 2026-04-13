# για να λειτουργεισει σωστα το αρχειο πρεπει στις σειρες 17,51 κα 163 να θεσετε τα δικα σας file paths ετσι ωστε να αναζητηθουν σωστα τα στοιχεια και να αποθηεκευτει το solution file στο σωστο σημειο

import random

class Lesson: # δημιουργο μια κλαση αντικειμενων για τα μαθηματα
    def __init__(self, lesson_id, date_and_time, rooms, semester, teacher, nu_supervisors):
        self.id = lesson_id # Το id του μαθηματος σε μορφη αριθμου
        self.date_and_time = date_and_time # η μερα και η ωρα εξετεσης του μαθηματος
        self.rooms = rooms # η αιθουσα εξετασης
        self.semester = semester # το εξαμηνο 
        self.teacher = teacher # διδασκον καθηγητης
        self.nu_supervisors = int(nu_supervisors) # αριθμος εποπτων που χρειαζονται
        self.super = []

import csv

path = r"c:\Users\psnko\Desktop\python\lessons.csv"

with open(path, 'r', encoding='utf-8') as csv_file:
    csv_reader = csv.reader(csv_file)
    header = next(csv_reader)
    lessons = [] # αυτη η λιστα θα περιεχει ολες τις λιστες με τα μαθηματα-lessons ( οπου το καθε ενα εχει τις δικες του ιδιοητες )
    exams = [] # αυτη η λιστα θα περιεχει το ΙD καθε μαθηματος 

    str_super = [] # ενω αυτη η λιστα περιεχει το αριθμο των supervisors που χρειαζονται πριν τις παραμετροποιησεις ( starting number of supervisors )
    for row in csv_reader:
        lesson_id, date_and_time, rooms, semester, teacher, nu_supervisors = row # θετει στο row τα στοιχεια της σειρεας ενα προς ενα με τη σειρα που ειναι στο cvs

        #θετω τις ιδιοτητες του καθε αντικειμενου και γεμιζω τις λιστες                                                    
        lesson_id = int(lesson_id)
        nu_supervisors = int(nu_supervisors)
        lesson_e = Lesson(lesson_id, date_and_time, rooms, semester, teacher, nu_supervisors)
        # γεμιζω τις λιστες
        lessons.append(lesson_e)
        exams.append(lesson_id)
        str_super.append(nu_supervisors)                    


class supervisor: #klasi ton supervisors
    def __init__(self,supervisor_id,full_name,email,nu_lessons,restrictions,pref=[],rem_res=0):
        self.id = supervisor_id # id εποπτη σε μορφη αριθμου
        self.name = full_name # ονομα εποπτη
        self.email = email # email εποπτη
        self.nu_lessons = int(nu_lessons) # αριθμος μαθηματων που πρεπει να εποπτευσει
        self.restrictions = restrictions # restrictions εποπτη
        self.pref = pref # ids of the prefered lessons
        self.rem_res = rem_res # removed resrtictions count

import csv

path = r"c:\Users\psnko\Desktop\python\supervisors.csv" # θεση αρχειου lessons.csv
# ανοιγω και διαβαζω το αρχειο των supervisors 
with open(path , 'r' , encoding='utf-8') as csv_file: # ανοιγω το αρχειο

    csv_reader = csv.reader(csv_file)
    header = next(csv_reader )
    supervisors = [] # η λιστα αυτη θα περιεχει ολα τα αντικειμενα τις κλασης supervisors δλδ ολους τους εποπτες

    # θετω σειρες και ιδιοτητες αντικειμενων για καθε στοιχειο στο csv
    for row in csv_reader: 
        supervisor_id, full_name, email, nu_lessons, restrictions = row
        nu_lessons =  int(nu_lessons)
        restrictions = restrictions[1:-1].split() # vgazei tis parenthesis sto telos kai sthn arxi
        restrictions =  [int(num) for num in restrictions] # kanei to restriction list me tous arithmous tou restiction


        while len(restrictions) > 5: # ean sta restrictions yparxoyn perisotera apo 5 tote vgazo ena tyxaio
            random_element = random.choice(restrictions)
            restrictions.remove(random_element)
            

            
        supervisor_e =  supervisor(supervisor_id, full_name ,email , nu_lessons ,restrictions)
        print('This are the possible exams IDs',exams)
    # setting prefrences
        pref = []


        i = int(input(f'How many preferences do you Mr/Ms {full_name} have (0-2): '))
        while (i < 0 or i > 2) :
            print ('I am sorry but you did not enter a valid number, please type a number between 0 and 2 or exit')
            i = int(input())

        l1,l2 = 0,0
        count = 0
        if i == 0:
            print ('no prefrences thats alright') 
            removed_exam = exams
            removed_exam = [element for element in removed_exam if element not in supervisor_e.restrictions]
            l1 = random.choice(removed_exam)
            l2 = random.choice(removed_exam)

        if i > 0:

            while count < i :
                
                l = int(input('Type the ID of the lesson you would rather supervise: '))
                if l in exams:
                    pref.append(l)
                    print ('Your prefred lesson lesson with ID: ', l ,' has been saved')
                    count += 1
                    l+=1
                else:
                    print ('You entered a wrong value please type again')
        else:
            pref.append(l1)
            pref.append(l2)
        supervisor_e =  supervisor(supervisor_id, full_name ,email , nu_lessons ,restrictions,pref)
        supervisors.append(supervisor_e)



# setting superviors in lessons only with prefrences in mind
for lesson in lessons:
    l = []
    for supervisor in supervisors:

        if lesson.id in supervisor.pref and lesson.nu_supervisors > 0 and supervisor.nu_lessons > 0 and not([supervisor.name,supervisor.email] in (lesson.super ) ):
            lesson.nu_supervisors -= 1
            supervisor.nu_lessons -= 1
            lesson.super.append([supervisor.name,supervisor.email])

    




# setting general supervisors in lessons with their personal restrictions in mind

for lesson in lessons: 
    if lesson.nu_supervisors > 0:
        for supervisor in supervisors:
            if not[supervisor.name,supervisor.email] in lesson.super and not((lesson.id in supervisor.restrictions)) and supervisor.nu_lessons > 0 and lesson.nu_supervisors > 0 :
                lesson.nu_supervisors -= 1
                supervisor.nu_lessons -= 1
                lesson.super.append([supervisor.name,supervisor.email])

#restrictions bypass 
for lesson in lessons:
    if lesson.nu_supervisors > 0:
        min = 1000
        for supervisor in supervisors:
            if supervisor.nu_lessons > 0 and lesson.id in restrictions and not([supervisor.name,supervisor.email] in (lesson.super ) ):
                if min > supervisor.rem_res:
                    min = supervisor.rem_res
                    e_super = supervisor

    

        if min != 1000 : 
            lesson.nu_supervisors -= 1
            e_super.nu_lessons -= 1
            e_super.rem_res += 1
            lesson.super.append([supervisor.name,supervisor.email])


#δημιουργεια και τοποθετηση του τελικου αρχειου


import os
path = r"c:\Users\psnko\Desktop\python"  # θεση αρχειου ergasia.txt
os.makedirs(path,exist_ok=True)
with open(os.path.join(path,'my_solution101.txt'),'w', encoding='utf-8') as file:
    
    for lesson in lessons:
        file.write(f'\nExam {lesson.id} ({lesson.nu_supervisors} more supervisors needed ) with supervisors: \n')
        for i in lesson.super:
                writer = i[0]+' '+i[1]
                file.write(f'{writer} \n')


print('end')

# Σολωμος Κωνσταντινος p3230192
# Γκιων Ελευθερία-Μυρτιδιώτισσα p3230034
# Σοφικίτης Ευάγγελος p3230194