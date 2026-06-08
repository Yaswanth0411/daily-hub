from decimal import Decimal

from django.db import models
from django.utils import timezone


class AppProfile(models.Model):
    """Personal branding — one profile for your daily app."""
    owner_name = models.CharField(max_length=50, default="Ranga")
    app_title = models.CharField(max_length=60, default="My Daily Hub")
    tagline = models.CharField(
        max_length=120,
        default="Build habits. Track time. Stay focused.",
    )

    class Meta:
        verbose_name = "App Profile"
        verbose_name_plural = "App Profile"

    def __str__(self):
        return self.app_title

    @classmethod
    def get(cls):
        profile, _ = cls.objects.get_or_create(pk=1)
        return profile


def format_hours(value):
    """Format a hour value for display (e.g. 1, 1.5, 0.25)."""
    value = float(value)
    if value == int(value):
        return f"{int(value)} hr"
    return f"{value:g} hr"


class DailyTask(models.Model):
    """A habit you want to do every day (e.g. exercise, read)."""
    name = models.CharField(max_length=100)
    planned_hours = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        default=Decimal("1.00"),
        help_text="How many hours you plan to spend on this task each day.",
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    @property
    def planned_minutes(self):
        return int(float(self.planned_hours) * 60)

    @property
    def planned_hours_display(self):
        return format_hours(self.planned_hours)

    def __str__(self):
        return self.name


class DailyCompletion(models.Model):
    """Tracks one daily task on one date — completion + time spent."""
    task = models.ForeignKey(DailyTask, on_delete=models.CASCADE, related_name="completions")
    date = models.DateField()
    completed = models.BooleanField(default=False)
    actual_minutes = models.PositiveIntegerField(default=0)
    timer_started_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ["task", "date"]
        ordering = ["-date"]

    @property
    def actual_hours(self):
        return round(self.actual_minutes / 60, 2)

    @property
    def actual_hours_display(self):
        return format_hours(self.actual_hours)

    @property
    def time_diff_minutes(self):
        return self.actual_minutes - self.task.planned_minutes

    @property
    def time_diff_hours(self):
        return round(self.time_diff_minutes / 60, 2)

    @property
    def on_track(self):
        return self.actual_minutes >= self.task.planned_minutes

    def __str__(self):
        return f"{self.task.name} on {self.date} ({self.actual_hours_display})"


class RestrictionTask(models.Model):
    """An activity with a weekly limit (e.g. watch max 7 movies/week)."""
    name = models.CharField(max_length=100)
    unit_label = models.CharField(
        max_length=30,
        blank=True,
        default="times",
        help_text="What you're counting, e.g. movies, episodes, snacks.",
    )
    weekly_limit = models.PositiveIntegerField(
        help_text="How many times you're allowed to do this per week."
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} (max {self.weekly_limit} {self.unit_label}/week)"


class PomodoroSession(models.Model):
    """A completed Pomodoro work or break session."""

    SESSION_WORK = "work"
    SESSION_SHORT_BREAK = "short_break"
    SESSION_LONG_BREAK = "long_break"
    SESSION_CHOICES = [
        (SESSION_WORK, "Work"),
        (SESSION_SHORT_BREAK, "Short Break"),
        (SESSION_LONG_BREAK, "Long Break"),
    ]

    session_type = models.CharField(max_length=20, choices=SESSION_CHOICES)
    duration_minutes = models.PositiveIntegerField()
    task = models.ForeignKey(
        DailyTask,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="pomodoro_sessions",
    )
    date = models.DateField()
    completed_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["-completed_at"]

    def __str__(self):
        label = self.get_session_type_display()
        if self.task:
            return f"{label} — {self.task.name} ({self.date})"
        return f"{label} ({self.date})"


class RestrictionLog(models.Model):
    """Each time you do a restricted activity, log it here."""
    task = models.ForeignKey(RestrictionTask, on_delete=models.CASCADE, related_name="logs")
    date = models.DateField()
    logged_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["-date", "-logged_at"]

    def __str__(self):
        return f"{self.task.name} on {self.date}"
