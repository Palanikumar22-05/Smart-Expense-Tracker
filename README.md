# Smart Expense Tracker (Django)

A user-friendly web application built with Django to help track and analyse personal expenses.  
Users can sign up, log in, add/edit/delete expenses, view a category-wise pie chart, and download their expense history as a CSV file.

## Features

- Secure User Authentication (Signup / Login / Logout)  
- Add, Edit, Delete Expense Entries  
- Dashboard with Total Expense and Category-Wise Pie Chart  
- Downloadable CSV Report of Expenses  
- Responsive UI built with Bootstrap & Chart.js  

## Tech Stack

- Backend: Python, Django  
- Frontend: HTML5, CSS3, Bootstrap 5  
- Database: SQLite (default)  
- Visualization: Chart.js  

## Getting Started

### Setup

1. Clone the repository  
    ```bash
    git clone https://github.com/Palanikumar22-05/Smart-Expense-Tracker.git
    cd Smart-Expense-Tracker
    ```

2. Create and activate a virtual environment  
    ```bash
    python -m venv venv
    venv\Scripts\activate  # Windows
    ```

3. Install dependencies  
    ```bash
    pip install -r requirements.txt
    ```

4. Run database migrations  
    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```

5. Start the development server  
    ```bash
    python manage.py runserver
    ```

Visit `http://127.0.0.1:8000/` to view the application.

## CSV Report Download

The “Download CSV” button exports expense data into a `expense_report.csv` file with columns:  
`Date, Description, Amount, Category, Notes`.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Author

**Palanikumar J** – Smart Expense Tracker Project  
