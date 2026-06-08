from datetime import date, timedelta

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import AppProfileForm, DailyTaskForm, RestrictionTaskForm
from .models import (
    AppProfile,
    DailyCompletion,
    DailyTask,
    PomodoroSession,
    RestrictionLog,
    RestrictionTask,
    format_hours,
)


def get_week_start(day=None):
    """Return Monday of the week containing `day`."""
    day = day or date.today()
    return day - timedelta(days=day.weekday())


def get_greeting():
    hour = timezone.localtime().hour
    if hour < 12:
        return "Good morning"
    if hour < 17:
        return "Good afternoon"
    return "Good evening"


def home(request):
    today = date.today()
    week_start = get_week_start(today)
    week_end = week_start + timedelta(days=6)
    profile = AppProfile.get()

    tasks = DailyTask.objects.filter(is_active=True)
    for task in tasks:
        DailyCompletion.objects.get_or_create(task=task, date=today)

    completions = DailyCompletion.objects.filter(
        date=today, task__is_active=True
    ).select_related("task")
    done_count = completions.filter(completed=True).count()
    total_tasks = completions.count()
    study_minutes = sum(c.actual_minutes for c in completions)
    pomodoro_count = PomodoroSession.objects.filter(
        date=today, session_type=PomodoroSession.SESSION_WORK
    ).count()

    restrictions = RestrictionTask.objects.filter(is_active=True)
    restriction_alerts = []
    for task in restrictions:
        count = RestrictionLog.objects.filter(
            task=task, date__gte=week_start, date__lte=week_end
        ).count()
        restriction_alerts.append({
            "task": task,
            "count": count,
            "remaining": max(task.weekly_limit - count, 0),
            "over_limit": count > task.weekly_limit,
        })

    return render(request, "planner/home.html", {
        "today": today,
        "profile": profile,
        "greeting": get_greeting(),
        "completions": completions[:5],
        "done_count": done_count,
        "total_tasks": total_tasks,
        "study_minutes": study_minutes,
        "study_hours_display": format_hours(study_minutes / 60),
        "pomodoro_count": pomodoro_count,
        "restriction_alerts": restriction_alerts,
    })


def daily(request):
    today = date.today()
    tasks = DailyTask.objects.filter(is_active=True)

    for task in tasks:
        DailyCompletion.objects.get_or_create(task=task, date=today)

    completions = DailyCompletion.objects.filter(
        date=today, task__is_active=True
    ).select_related("task")

    return render(request, "planner/daily.html", {
        "today": today,
        "completions": completions,
        "now_timestamp": int(timezone.now().timestamp()),
    })


@require_POST
def toggle_daily(request, completion_id):
    completion = get_object_or_404(DailyCompletion, pk=completion_id)
    completion.completed = not completion.completed
    completion.save()
    return redirect("daily")


@require_POST
def start_timer(request, completion_id):
    completion = get_object_or_404(DailyCompletion, pk=completion_id)
    if not completion.timer_started_at:
        completion.timer_started_at = timezone.now()
        completion.save()
    return redirect("daily")


@require_POST
def stop_timer(request, completion_id):
    completion = get_object_or_404(DailyCompletion, pk=completion_id)
    if completion.timer_started_at:
        elapsed = timezone.now() - completion.timer_started_at
        minutes = max(1, int(elapsed.total_seconds() // 60))
        completion.actual_minutes += minutes
        completion.timer_started_at = None
        completion.save()
        messages.success(
            request,
            f"Added {format_hours(minutes / 60)} to {completion.task.name}.",
        )
    return redirect("daily")


@require_POST
def add_hours(request, completion_id):
    completion = get_object_or_404(DailyCompletion, pk=completion_id)
    try:
        hours = float(request.POST.get("hours", 0))
    except (TypeError, ValueError):
        hours = 0

    if hours > 0:
        minutes = int(hours * 60)
        completion.actual_minutes += minutes
        completion.save()
        messages.success(
            request,
            f"Added {format_hours(hours)} to {completion.task.name}.",
        )
    return redirect("daily")


def weekly(request):
    week_start = get_week_start()
    week_end = week_start + timedelta(days=6)
    week_days = [week_start + timedelta(days=i) for i in range(7)]

    restrictions = RestrictionTask.objects.filter(is_active=True)
    restriction_data = []

    for task in restrictions:
        count = RestrictionLog.objects.filter(
            task=task,
            date__gte=week_start,
            date__lte=week_end,
        ).count()
        remaining = max(task.weekly_limit - count, 0)
        restriction_data.append({
            "task": task,
            "count": count,
            "remaining": remaining,
            "over_limit": count > task.weekly_limit,
            "over_by": max(count - task.weekly_limit, 0),
            "at_limit": count >= task.weekly_limit,
        })

    daily_tasks = DailyTask.objects.filter(is_active=True)
    daily_grid = []
    for task in daily_tasks:
        completions = {
            c.date: c
            for c in DailyCompletion.objects.filter(
                task=task,
                date__gte=week_start,
                date__lte=week_end,
            )
        }
        daily_grid.append({
            "task": task,
            "days": [(d, completions.get(d)) for d in week_days],
            "week_total_actual_hours": round(
                sum(c.actual_minutes for c in completions.values()) / 60, 2
            ),
            "week_total_planned_hours": round(float(task.planned_hours) * 7, 2),
        })

    return render(request, "planner/weekly.html", {
        "week_start": week_start,
        "week_end": week_end,
        "week_days": week_days,
        "restriction_data": restriction_data,
        "daily_grid": daily_grid,
    })


def settings_view(request):
    profile = AppProfile.get()
    profile_form = AppProfileForm(instance=profile, prefix="profile")
    daily_form = DailyTaskForm(prefix="daily")
    restriction_form = RestrictionTaskForm(prefix="restriction")
    editing_daily_id = None
    editing_restriction_id = None
    edit_daily_form = None
    edit_restriction_form = None

    if request.method == "POST":
        if "save_profile" in request.POST:
            profile_form = AppProfileForm(request.POST, instance=profile, prefix="profile")
            if profile_form.is_valid():
                profile_form.save()
                messages.success(request, "Profile updated.")
                return redirect("settings")

        elif "add_daily" in request.POST:
            daily_form = DailyTaskForm(request.POST, prefix="daily")
            if daily_form.is_valid():
                daily_form.save()
                messages.success(request, "Daily task added.")
                return redirect("settings")

        elif "add_restriction" in request.POST:
            restriction_form = RestrictionTaskForm(request.POST, prefix="restriction")
            if restriction_form.is_valid():
                restriction_form.save()
                messages.success(request, "Restriction task added.")
                return redirect("settings")

        elif "save_daily" in request.POST:
            task = get_object_or_404(DailyTask, pk=request.POST.get("task_id"))
            edit_daily_form = DailyTaskForm(request.POST, instance=task)
            if edit_daily_form.is_valid():
                edit_daily_form.save()
                messages.success(request, f"Updated: {task.name}")
                return redirect("settings")
            editing_daily_id = task.id

        elif "save_restriction" in request.POST:
            task = get_object_or_404(RestrictionTask, pk=request.POST.get("task_id"))
            edit_restriction_form = RestrictionTaskForm(request.POST, instance=task)
            if edit_restriction_form.is_valid():
                edit_restriction_form.save()
                messages.success(request, f"Updated: {task.name}")
                return redirect("settings")
            editing_restriction_id = task.id

    else:
        if request.GET.get("edit_daily"):
            task = get_object_or_404(DailyTask, pk=request.GET["edit_daily"])
            editing_daily_id = task.id
            edit_daily_form = DailyTaskForm(instance=task)

        if request.GET.get("edit_restriction"):
            task = get_object_or_404(RestrictionTask, pk=request.GET["edit_restriction"])
            editing_restriction_id = task.id
            edit_restriction_form = RestrictionTaskForm(instance=task)

    return render(request, "planner/settings.html", {
        "profile_form": profile_form,
        "daily_tasks": DailyTask.objects.all(),
        "restriction_tasks": RestrictionTask.objects.all(),
        "daily_form": daily_form,
        "restriction_form": restriction_form,
        "editing_daily_id": editing_daily_id,
        "editing_restriction_id": editing_restriction_id,
        "edit_daily_form": edit_daily_form,
        "edit_restriction_form": edit_restriction_form,
    })


@require_POST
def log_restriction(request, task_id):
    task = get_object_or_404(RestrictionTask, pk=task_id, is_active=True)
    week_start = get_week_start()
    week_end = week_start + timedelta(days=6)
    count = RestrictionLog.objects.filter(
        task=task, date__gte=week_start, date__lte=week_end
    ).count()

    if count >= task.weekly_limit:
        messages.warning(
            request,
            f"You've hit your limit for {task.name} ({task.weekly_limit} {task.unit_label}/week). "
            "Logged anyway — stay aware!",
        )
    else:
        messages.info(request, f"+1 {task.unit_label}: {task.name}")

    RestrictionLog.objects.create(task=task, date=date.today())
    return redirect("weekly")


@require_POST
def undo_restriction(request, task_id):
    task = get_object_or_404(RestrictionTask, pk=task_id)
    week_start = get_week_start()
    log = (
        RestrictionLog.objects.filter(task=task, date__gte=week_start)
        .order_by("-logged_at")
        .first()
    )
    if log:
        log.delete()
        messages.success(request, f"Removed 1 {task.unit_label} from {task.name}.")
    return redirect("weekly")


@require_POST
def toggle_task_active(request, task_type, task_id):
    if task_type == "daily":
        task = get_object_or_404(DailyTask, pk=task_id)
    else:
        task = get_object_or_404(RestrictionTask, pk=task_id)

    task.is_active = not task.is_active
    task.save()
    return redirect("settings")


POMODORO_WORK_MINUTES = 25
POMODORO_SHORT_BREAK_MINUTES = 5
POMODORO_LONG_BREAK_MINUTES = 15


def pomodoro(request):
    today = date.today()
    study_tasks = DailyTask.objects.filter(is_active=True)
    today_sessions = PomodoroSession.objects.filter(date=today)
    work_count = today_sessions.filter(session_type=PomodoroSession.SESSION_WORK).count()
    total_study_minutes = sum(
        s.duration_minutes
        for s in today_sessions.filter(session_type=PomodoroSession.SESSION_WORK)
    )

    return render(request, "planner/pomodoro.html", {
        "today": today,
        "study_tasks": study_tasks,
        "today_sessions": today_sessions[:10],
        "work_count": work_count,
        "total_study_minutes": total_study_minutes,
        "work_minutes": POMODORO_WORK_MINUTES,
        "short_break_minutes": POMODORO_SHORT_BREAK_MINUTES,
        "long_break_minutes": POMODORO_LONG_BREAK_MINUTES,
    })


@require_POST
def complete_pomodoro(request):
    today = date.today()
    session_type = request.POST.get("session_type", PomodoroSession.SESSION_WORK)
    try:
        duration = int(request.POST.get("duration_minutes", POMODORO_WORK_MINUTES))
    except (TypeError, ValueError):
        duration = POMODORO_WORK_MINUTES

    task = None
    task_id = request.POST.get("task_id")
    if task_id:
        task = DailyTask.objects.filter(pk=task_id, is_active=True).first()

    PomodoroSession.objects.create(
        session_type=session_type,
        duration_minutes=duration,
        task=task if session_type == PomodoroSession.SESSION_WORK else None,
        date=today,
    )

    if session_type == PomodoroSession.SESSION_WORK and task:
        completion, _ = DailyCompletion.objects.get_or_create(task=task, date=today)
        completion.actual_minutes += duration
        completion.save()
        messages.success(
            request,
            f"Pomodoro complete! +{format_hours(duration / 60)} added to {task.name}.",
        )
    elif session_type == PomodoroSession.SESSION_WORK:
        messages.success(request, "Pomodoro complete! Great focus session.")
    else:
        messages.info(request, "Break finished. Ready for another round?")

    return redirect("pomodoro")
