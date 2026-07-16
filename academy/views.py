from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView
from django.db.models import Avg, Count
from django.db import connection

from .forms import StudentRegistrationForm
from .models import Student, Enrollment, Course


def register(request):

    if request.method == "POST":

        form = StudentRegistrationForm(request.POST)

        if form.is_valid():

            user = form.save(commit=False)

            user.set_password(
                form.cleaned_data['password']
            )

            user.save()

            Student.objects.create(
                user=user
            )

            return redirect('login')

    else:

        form = StudentRegistrationForm()


    return render(
        request,
        'register.html',
        {
            'form': form
        }
    )



def home(request):
    return render(request, 'home.html')

class MyEnrollmentsView(LoginRequiredMixin, ListView):
    model = Enrollment
    template_name = 'my_enrollments.html'
    context_object_name = 'enrollments'

    def get_queryset(self):
        return Enrollment.objects.filter(student__user=self.request.user)



def query_results(request):

    # select_related()
    courses = Course.objects.select_related('instructor')


    # annotate average rating + total enrollments
    annotated_courses = Course.objects.annotate(
        avg_rating=Avg('review__rating'),
        total_enrollments=Count('enrollment')
    )


    # Top 5 highest rated courses
    top_courses = Course.objects.annotate(
        avg_rating=Avg('review__rating')
    ).order_by('-avg_rating')[:5]


    # Raw SQL query
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT 
                auth_user.username,
                COUNT(academy_enrollment.id) AS total_courses
            FROM academy_student
            INNER JOIN auth_user
            ON academy_student.user_id = auth_user.id
            INNER JOIN academy_enrollment
            ON academy_student.id = academy_enrollment.student_id
            GROUP BY auth_user.username
            HAVING COUNT(academy_enrollment.id) > 3;
        """)

        students = cursor.fetchall()


    return render(
        request,
        'query_results.html',
        {
            'courses': courses,
            'annotated_courses': annotated_courses,
            'top_courses': top_courses,
            'students': students,
        }
    )