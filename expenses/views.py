from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.http import HttpResponse
from .models import Expense
from .forms import ExpenseForm
import json


# SIGNUP
def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect("signup")

        User.objects.create_user(username=username, password=password)
        messages.success(request, "Account created successfully! Please login.")
        return redirect("login")

    return render(request, "auth/signup.html")


# LOGIN
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("dashboard")
        else:
            messages.error(request, "❌ Incorrect username or password")
            return redirect("login")

    return render(request, "auth/login.html")


# LOGOUT
@login_required
def logout_view(request):
    logout(request)
    return redirect("login")


# FORGOT PASSWORD (DEMO)
def forgot_password(request):
    if request.method == "POST":
        messages.success(request, "Password reset link sent to your email (Demo).")
        return redirect("login")

    return render(request, "auth/forgot_password.html")


# DASHBOARD (FINAL FIXED)
@login_required
def dashboard(request):
    expenses = Expense.objects.filter(user=request.user).order_by("-date")

    category_totals = {}
    for e in expenses:
        category_totals[e.category] = category_totals.get(e.category, 0) + float(e.amount)

    if category_totals:
        labels = list(category_totals.keys())
        values = list(category_totals.values())
    else:
        labels = ["No Data"]
        values = [1]

    chart_data = {
        "labels": labels,
        "data": values
    }

    return render(request, "expenses/dashboard.html", {
        "expenses": expenses,
        "chart_data": json.dumps(chart_data),
        "total_expense": sum(values) if category_totals else 0
    })


# ADD EXPENSE
@login_required
def add_expense(request):
    if request.method == "POST":
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            messages.success(request, "Expense added successfully!")
            return redirect("dashboard")
    else:
        form = ExpenseForm()

    return render(request, "expenses/add_expense.html", {"form": form})


# EDIT EXPENSE
@login_required
def edit_expense(request, id):
    expense = get_object_or_404(Expense, id=id, user=request.user)

    if request.method == "POST":
        form = ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            messages.success(request, "Expense updated successfully!")
            return redirect("dashboard")
    else:
        form = ExpenseForm(instance=expense)

    return render(request, "expenses/edit_expense.html", {"form": form})


# DELETE EXPENSE
@login_required
def delete_expense(request, id):
    expense = get_object_or_404(Expense, id=id, user=request.user)
    expense.delete()
    messages.success(request, "Expense deleted successfully!")
    return redirect("dashboard")


# DOWNLOAD REPORT (CSV)

@login_required
def download_report(request):
    expenses = Expense.objects.filter(user=request.user)

    csv_data = "Date,Description,Amount,Category,Notes\n"

    for e in expenses:
        description = str(e.description).replace(",", " ")
        category = str(e.category).replace(",", " ")
        notes = str(e.notes).replace(",", " ")

        csv_data += f"{e.date},{description},{e.amount},{category},{notes}\n"

    response = HttpResponse(csv_data, content_type="text/csv")
    response['Content-Disposition'] = 'attachment; filename="expense_report.csv"'

    return response
