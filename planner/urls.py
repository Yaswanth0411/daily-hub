from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("daily/", views.daily, name="daily"),
    path("daily/toggle/<int:completion_id>/", views.toggle_daily, name="toggle_daily"),
    path("daily/timer/start/<int:completion_id>/", views.start_timer, name="start_timer"),
    path("daily/timer/stop/<int:completion_id>/", views.stop_timer, name="stop_timer"),
    path("daily/add-hours/<int:completion_id>/", views.add_hours, name="add_hours"),
    path("pomodoro/", views.pomodoro, name="pomodoro"),
    path("pomodoro/complete/", views.complete_pomodoro, name="complete_pomodoro"),
    path("weekly/", views.weekly, name="weekly"),
    path("weekly/log/<int:task_id>/", views.log_restriction, name="log_restriction"),
    path("weekly/undo/<int:task_id>/", views.undo_restriction, name="undo_restriction"),
    path("settings/", views.settings_view, name="settings"),
    path("settings/toggle/<str:task_type>/<int:task_id>/", views.toggle_task_active, name="toggle_task_active"),
]
