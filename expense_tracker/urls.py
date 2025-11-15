from django.contrib import admin
from django.urls import path
from expenses.views import (
    signup_view, login_view, logout_view,
    dashboard, add_expense, edit_expense,
    delete_expense, download_report,
    forgot_password
)

urlpatterns = [
    path('admin/', admin.site.urls),

    # Dashboard
    path('', dashboard, name='dashboard'),

    # Authentication
    path('signup/', signup_view, name='signup'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('forgot-password/', forgot_password, name='forgot_password'),

    # Expenses CRUD
    path('add/', add_expense, name='add_expense'),
    path('edit/<int:id>/', edit_expense, name='edit_expense'),
    path('delete/<int:id>/', delete_expense, name='delete_expense'),

    # Report
    path('download/', download_report, name='download_report'),
]
