from django.db import models
from django.conf import settings

class Course(models.Model):
    name=models.Charfield(max_length=142, null=False, blank=False)
    course_code= models.charField(max_length=123, unique=True)
    department= models.Charfield(max_length=255)

    def __str__(self)-> str:
        return f"{self.course_code} - {self.name}"


class ClassAssigning(models.Model):
    course=models.ForeignKey(Course, on_delete=models.CASCADE, related_name='class_assignements')
    teacher=models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete= models.CASCADE, related_name='teaching_assignement ',
        limit_choices_to= {'role': 'TEACHER'},
    )
    
    students= models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='enrolled_classes',
        limit_choices_to={'role':'STUDENT'} ,
        blank= True,
        )                                                       )

    timetable= models.JSONField(default=dict, blank=True)
    
    def __str__(self)-> str:
        return f"{self.course.course_code} - {self.teacher.username}"
    

    class AttendanceRecord(models.Models):
        class Status(models.Models):
            PRESENT= 'PRESENT', 'present'
            ABSENT= 'ABSENT', 'absent'

        student=models.ForeignKey(
            settings.AUTH_USER_MODEL,
            related_name='student', blank=False,
        )
        
        class_assigning= models.ForeignKey(
            ClassAssigning,
            on_delete= models.CASCADE,
            related_name= 'assigning_records',
             
        )

        date=models.DateField()
        status= models.Charfield(max_length=123, choice= Status.choices)

        class Meta:
            unique_together= ('student', 'class_assignment', 'data')


        def __str__(self) -> str:
            return f"{self.student.username} - {self.class_assigning}- {self.date}-{self.status}"

        
    class Animal():
        def sound(self):
            return "some sound"

    class Dog(Animal):
        def sound(self):
            return "woof"

    print(Dog().sound())












# Create your models here.
