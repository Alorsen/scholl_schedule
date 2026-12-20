from django.db import models


class Subject(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Teacher(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    subject = models.ForeignKey(
        Subject,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="teachers",
    )

    def __str__(self):
        subject_name = self.subject.name if self.subject else "Без предмета"
        return f"{self.last_name} {self.first_name} ({subject_name})"


class Class(models.Model):
    name = models.CharField(max_length=100, unique=True)
    year = models.PositiveSmallIntegerField(default=1)

    def __str__(self):
        return f"{self.name} ({self.year} рік)"


class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    school_class = models.ForeignKey(
        Class,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="students",
    )

    def __str__(self):
        class_name = self.school_class.name if self.school_class else "Без класу"
        return f"{self.last_name} {self.first_name} ({class_name})"


class Schedule(models.Model):
    day_of_week = models.CharField(max_length=30)
    start_time = models.TimeField()
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="schedules",
    )
    school_class = models.ForeignKey(
        Class,
        on_delete=models.CASCADE,
        related_name="schedules",
    )
    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE,
        related_name="schedules",
    )

    def __str__(self):
        return (
            f"{self.day_of_week} {self.start_time.strftime('%H:%M')} — "
            f"{self.school_class.name}: {self.subject.name} ({self.teacher.last_name})"
        )


class Grade(models.Model):
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="grades",
    )
    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name="grades",
    )
    value = models.PositiveSmallIntegerField()
    date = models.DateField()

    def __str__(self):
        return (
            f"{self.student.last_name} {self.student.first_name} — "
            f"{self.subject.name}: {self.value} ({self.date})"
        )
