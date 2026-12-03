
from django.shortcuts import render
from django.contrib import messages

from .models import SecurityActivity
from .utils import analyze_headers, analyze_log_text

MAX_LOG_SIZE = 1024 * 1024  # 1 MB



def dashboard(request):
    stats = {
        "tools_available": 6,
        "active_scans": 0,
        "security_mode": "DEFENSE",
    }

    recent_activities = SecurityActivity.objects.all()[:10]

    return render(request, "core/dashboard.html", {
        "stats": stats,
        "recent_activities": recent_activities,
    })


def password_check(request):
    return render(request, "core/password_check.html")


def hash_tool(request):
    return render(request, "core/hash_tool.html")


def header_analyzer(request):
    result = None
    raw_headers = ""

    if request.method == "POST":
        raw_headers = request.POST.get("headers", "").strip()

        if raw_headers:
            result = analyze_headers(raw_headers)

            SecurityActivity.objects.create(
                activity_type="headers",
                summary=f"Header analysis completed: {result['score']}% coverage"
            )
        else:
            messages.error(request, "Please enter HTTP response headers.")

    return render(request, "core/header_analyzer.html", {
        "result": result,
        "raw_headers": raw_headers,
    })


def log_analyzer(request):
    result = None

    if request.method == "POST":
        uploaded = request.FILES.get("logfile")

        if not uploaded:
            messages.error(request, "Choose a log file first.")

        elif not uploaded.name.lower().endswith((".txt", ".log")):
            messages.error(request, "Only .txt and .log files are supported.")

        elif uploaded.size > MAX_LOG_SIZE:
            messages.error(request, "The log file must be 1 MB or smaller.")

        else:
            content = uploaded.read().decode("utf-8", errors="replace")
            result = analyze_log_text(content)

            SecurityActivity.objects.create(
                activity_type="logs",
                summary=f"Log analysis completed: {len(result['matches'])} indicators found"
            )

    return render(request, "core/log_analyzer.html", {
        "result": result,
    })


def ai_assistant(request):
    return render(request, "core/ai_assistant.html")


def reports(request):
    return render(request, "core/reports.html")


def activity_history(request):
    activities = SecurityActivity.objects.all()

    return render(request, "core/activity_history.html", {
        "activities": activities,
    })
