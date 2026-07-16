from django.db import models
from django.contrib.auth.models import User


# Abstract Model
class BaseInfo(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True



# Instructor Model
class Instructor(models.Model):
    name = models.CharField(max_length=100)
    expertise = models.CharField(max_length=200)

    def __str__(self):
        return self.name



# Course Model
class Course(BaseInfo):
    title = models.CharField(max_length=200)

    instructor = models.ForeignKey(
        Instructor,
        on_delete=models.CASCADE
    )

    price = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    category = models.CharField(
        max_length=100
    )


    def __str__(self):
        return self.title



# Student Model
class Student(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    enrolled_date = models.DateField(
        auto_now_add=True
    )


    def __str__(self):
        return self.user.username



# Enrollment Model
class Enrollment(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    enrolled_on = models.DateField(
        auto_now_add=True
    )

    completed = models.BooleanField(
        default=False
    )



# Review Model
class Review(BaseInfo):

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    rating = models.IntegerField()

    comment = models.TextField()
