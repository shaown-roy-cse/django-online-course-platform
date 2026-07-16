from django.contrib import admin
from .models import Instructor, Course, Student, Enrollment, Review


admin.site.register(Instructor)
admin.site.register(Course)
admin.site.register(Student)
admin.site.register(Enrollment)
admin.site.register(Review)
