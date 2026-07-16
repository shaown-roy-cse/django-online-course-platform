from django.urls import path
from .views import register, home, MyEnrollmentsView, query_results

urlpatterns = [
    path(
        '',
        home,
        name='home'
    ),

   path(
    'query-results/',
    query_results,
    name='query_results'
    ),

    path(
        'my-enrollments/',
        MyEnrollmentsView.as_view(),
        name='my_enrollments'
    ),
]