import numpy as np
total_student=0
class person:
    list_name=[]
    def __init__(self,name,lastname):
        self.name=name
        self.lastname=lastname
        person.list_name.append(self)

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self,value):
        if not value.isalpha() or len(value)<2:
            raise ValueError('name must be contain only letters and have tow charactors at least')
        self._name=value
    
    @property
    def lastname(self):
        return self._lastname
    
    @lastname.setter
    def lastname(self,value):
        if not value.isalpha() or len(value)<2:
            raise ValueError('lastname must be contain only letters and have tow charactors at least')
        self._lastname=value

class student(person):
    total=0
    list_student_id=[]
    def __init__(self,name,lastname):
        super().__init__(name,lastname)

        student.total+=1
        self.make_student_id(name,lastname)
        student.list_student_id.append(self)

    def make_student_id(self,name,lastname):
        res=""
    
        a=ord(name[0])%32
        b=ord(name[1])%32
        c=ord(lastname[0])%32
        d=ord(lastname[1])%32

        for i in [a,b,c,d]:
            if i<10:
                res+="0"
                res+=str(i)
            else:
                res+=str(i)
        res+=str(student.total)
        self.student_id=res
        return res
    
    @classmethod
    def sort_n(cls):
        l=[]
        sort_name=sorted(cls.list_student_id,key=lambda stu: stu.name)
        for s in sort_name:
            l.append([s.name,s.lastname])
        return l          
    
    def __str__(self):
        return f"{self.name} {self.lastname} "

    @classmethod
    def deleting(cls, student_id):
        stu = None
        for s in cls.list_student_id:
            if s.student_id == student_id:
                stu = s
                break

        if stu is None:
            print("Student not found")
            return

        cls.list_student_id.remove(stu)
        if stu in person.list_name:
            person.list_name.remove(stu)

        print("Student deleted successfully.")
                
class Subject(object):
    total_subject=0
    list_subject=[]
    def __init__(self,subject,units):

        self.subject=subject
        self.units=int(units)
        Subject.total_subject+=1
        self.make_course_id()

        Subject.list_subject.append(self)

    def make_course_id(self):
        res=""
        a=ord(self.subject[0])%32
        if a < 10:
            res+='0'
            res+=str(a)
        else:
            res+=str(a)
        res+=str(Subject.total_subject)
        self.course_id=res
        return res

    def __str__(self):
        return f'({self.subject} , {self.course_id} ,{self.units})'

    @classmethod
    def del_subject(cls, course_id):
        sub = None
        for s in cls.list_subject:
            if s.course_id == course_id:
                sub = s
                break
            
        if sub is None:
            print("Subject not found")
            return
        cls.list_subject.remove(sub)

        management.all_student = [
            item for item in management.all_student
            if item.course_id != course_id]

        print("Subject deleted successfully.")

class management(object):
    all_student=[]
    def __init__(self,student_id,course_id,score):
        
        self.student_id=student_id
        self.course_id=course_id  
        self.score=score
        management.all_student.append(self)
    
    @property
    def score(self):
        return self._score
    
    @score.setter
    def score(self,value):
        if not(0<=value<=20):
            raise ValueError('score must be between 0 and 20')
        self._score=value
        
    @classmethod
    def information(cls,student_id,course_id):
        for i in cls.all_student:
            if i.student_id==student_id and i.course_id==course_id:
                return i.score
            
    @classmethod
    def get_score(cls,course):
        l=[]
        scores=sorted([s for s in cls.all_student if s.course_id==course ] , key=lambda sc:sc.score)
        for s in scores:
            for stu in student.list_student_id:
                if s.student_id==stu.student_id:
                    l.append([stu.name,stu.lastname,s.score])
        return l
    
    @classmethod
    def score2(cls,course):
        scores=[]
        for s in cls.all_student:
            if s.course_id==course:
                scores.append(s.score)
        matric=np.array(scores)
        print('--average--')
        print(np.mean(matric))
        print('--maximum--')
        print(np.max(matric))
        print('--minimum--')
        print(np.min(matric))
        print('--standard deviation--')
        print(np.std(matric))
    
    @classmethod
    def failed(cls,course):
        scores=[]
        failed=0
        passed=0
        for s in cls.all_student:
            if s.course_id==course:
                scores.append(s.score)
        for i in scores:
            if i<=10:
                failed+=1
            else:
                passed+=1
        print(f'{passed} students passed and {failed} students failed')

    @classmethod
    def deleting(cls,student_id):
        cls.all_student=[
            item for item in cls.all_student 
            if item.student_id != student_id]
    
    @classmethod
    def sort_unit(cls):
    
        units_dict = {}
        for item in cls.all_student:
            stu_id = item.student_id
        
            for sub in Subject.list_subject:
                if sub.course_id == item.course_id:
                    units_dict[stu_id] = units_dict.get(stu_id, 0) + sub.units
                    break
    
        sorted_students = sorted(
            student.list_student_id,
            key=lambda stu: units_dict.get(stu.student_id, 0),
            reverse=True )
        result = []
        for stu in sorted_students:
            result.append([stu.name, stu.lastname, units_dict.get(stu.student_id, 0)])
        return result

def main():
    while True:
        print('''
            1.add new pesron
            2.delete a student
            3.show students
            4.add a subject
            5.delete a subject
            6.show subjects
            7.add score and subject for student
            8.show a student information
            9.show a list which sorted by score
            10.show a list which sorted by names
            11.show a list which sorted by units
            12.show average and min and max and standard deviation
            13.fail and pass numbers
            ''')
        n=input("write >>>")

        if n=='q':
            break

        if int(n)==1:
            try:
                a,b=input("get your name,lastname >>").split()
                stu=student(a,b)
                print(stu.student_id)
            except ValueError as e:
                print(e)

        if int(n)==2:
            id=input("get a student id >>")
            objs=[student,management]
            for obj in objs:
                obj.deleting(id)
            
        if int(n)==3:
            for s in student.list_student_id:
                print(s)

        if int(n)==4:
            data,unit=input("add your subject and units>>").split()
            sub=Subject(data,unit)
            print(sub.course_id)

        if int(n)==5:
            data=input("add your subject id >>")
            Subject.del_subject(data)
        
        if int(n)==6:
            for s in Subject.list_subject:
                print(s)

        if int(n)==7:
            a,b=input("get your name,lastname >>").split()
            stu=None 
            for s in person.list_name:
               if s.name==a and s.lastname==b:
                   stu=s
                   break
            if stu is None:
               print('student not found')
               continue
            student_id1=stu.student_id

            sub=None
            c=input("get your sunject >>")
            for r in Subject.list_subject:
                if r.subject==c:
                    sub=r
                    break
            if sub is None:
                print('student not found')
                continue
            course_id1=sub.course_id
            
            try:
                score1=int(input("get score >>"))
                management(student_id1,course_id1,score1)
            except ValueError as e:
                print(e)

        if int(n)==8:
            id_s=input("get your student id >>")
            student_list=student.list_student_id
            subject_list=Subject.list_subject

            def get_student_info(student_id):
                for s in student_list:
                    if s.student_id==student_id:
                        return s
                print("this id is not existed")
                return None
                    
            def get_subject_info(id):
                for r in subject_list:
                    if r.course_id==id:
                        return r
                print("this id is not existsd")
                return None
                    
            awn1=get_student_info(id_s)
            if awn1 :
                name=awn1.name
                lastname=awn1.lastname
                
                id_c=input("get your subject id>>")
                awn2=get_subject_info(id_c)
                if awn2:
                    subject=awn2.subject
                    score=management.information(id_s,id_c)
                    print(f"name: {name} {lastname},subject: {subject},score: {score}")
        
        if int(n)==9:
            course=input("get your subject id >>")
            print(management.get_score(course))
        
        if int(n)==10:
            print(student.sort_n())

        if int(n)==11:
            print(management.sort_unit())

        if int(n)==12:
            course=input('get your subject id >>')
            management.score2(course)
        
        if int(n)==13:
            course=input('get your subject id >>')
            management.failed(course)
main()

            
