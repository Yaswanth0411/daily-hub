from django.contrib import admin

from .models import AppProfile, DailyCompletion, DailyTask, PomodoroSession, RestrictionLog, RestrictionTask

admin.site.register(AppProfile)
admin.site.register(DailyTask)
admin.site.register(DailyCompletion)
admin.site.register(PomodoroSession)
admin.site.register(RestrictionTask)
admin.site.register(RestrictionLog)
