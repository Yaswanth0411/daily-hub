from django import forms

from .models import AppProfile, DailyTask, RestrictionTask


class AppProfileForm(forms.ModelForm):
    class Meta:
        model = AppProfile
        fields = ["owner_name", "app_title", "tagline"]
        widgets = {
            "owner_name": forms.TextInput(attrs={"placeholder": "Your name"}),
            "app_title": forms.TextInput(attrs={"placeholder": "My Daily Hub"}),
            "tagline": forms.TextInput(attrs={"placeholder": "Your personal motto"}),
        }


class DailyTaskForm(forms.ModelForm):
    class Meta:
        model = DailyTask
        fields = ["name", "planned_hours"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "e.g. Study Python"}),
            "planned_hours": forms.NumberInput(
                attrs={"min": 0.25, "max": 24, "step": 0.25, "placeholder": "1.5"}
            ),
        }


class RestrictionTaskForm(forms.ModelForm):
    class Meta:
        model = RestrictionTask
        fields = ["name", "unit_label", "weekly_limit"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "e.g. Watch movies"}),
            "unit_label": forms.TextInput(attrs={"placeholder": "e.g. movies"}),
            "weekly_limit": forms.NumberInput(attrs={"min": 1, "max": 100}),
        }
