from django.urls import path
from . import views

urlpatterns=[
    path("", views.explore, name="explore"),
    # path("postsolution/<int:problem_id>",views.postsolution,name="postsolution"),
     path("delete/<int:problem_id>", views.delete_problem,name="delete_problem"),
     path("update/<int:problem_id>", views.update_problem ,name="update_problem"),
     path('add_jugaad/<int:problem_id>/', views.postsolution, name='add_jugaad')
]