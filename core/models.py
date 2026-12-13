from django.db import models

class Subject(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()

    def __str__(self):
        return self.name

class Teacher(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    subject = models.ForeignKey(Subject, on_delete=models.SET_NULL,related_name='teachers')

    def __str__(self):
        return f"{self.last_name} {self.first_name} ({self.subject.name})"

class Class(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    school_class = models.ForeignKey(Class, on_delete=models.SET_NULL,related_name='classes')

    def __str__(self):
        return  f"{self.last_name} {self.first_name} ({self.school_class.name})"
