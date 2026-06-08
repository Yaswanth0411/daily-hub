from datetime import date

from .models import AppProfile


def app_profile(request):
    return {
        "profile": AppProfile.get(),
        "today": date.today(),
    }
