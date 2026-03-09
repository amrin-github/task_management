from django.urls import path

from new_app import views, task_views

urlpatterns = [
    path("", views.home, name="home"),
    path("login_view", views.login_view, name="login_view"),
    path("logout_view", views.logout_view, name="logout_view"),
    path("task_base", task_views.task_base, name="task_base"),
    path("task_form", task_views.task_form, name="task_form"),
    path("task_add", task_views.task_add, name="task_add"),
    path("all_task", task_views.all_task, name="all_task"),
    path("edit_task/<int:id>", task_views.edit_task, name="edit_task"),
    path("delete/<int:id>", task_views.delete_task, name="delete_task"),
    path("details/<int:id>", task_views.details, name="details"),
]