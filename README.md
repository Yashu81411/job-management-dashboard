# Job Management Dashboard

A full-stack Job Management Dashboard built with Vue.js, Django, Django REST Framework (DRF), and PostgreSQL. The application enables users to create, manage, search, filter, duplicate, and analyze job postings through a modern and responsive user interface.

---

## Tech Stack

### Frontend

* Vue.js 3
* Vue Router
* Axios
* Chart.js

### Backend

* Django 4.2
* Django REST Framework
* PostgreSQL
* Django CORS Headers

---

## Features

### Job Dashboard

* Responsive card-based grid layout
* Job profile image display
* Job title and description preview
* Status and category badges
* Location information (City and State)
* Action menu with:

  * Edit Job
  * Delete Job
  * Duplicate Job

### Create / Edit Job

* Profile image upload with preview
* Job title input
* Multi-select status
* Multi-select category
* Address, City, and State fields
* Start Date and End Date selection
* Description field

### Search & Filter

* Search jobs by title
* Filter jobs by status
* Dynamic data updates

### Analytics Dashboard

* Status distribution chart
* City-wise job distribution chart
* State-wise job distribution chart

### Validation

#### Backend Validation

* Required field validation
* Date validation
* Start Date must be earlier than End Date

#### Frontend Validation

* Required field validation
* User-friendly validation messages

### Additional Features

* Loading indicators during API requests
* Empty state when no jobs are available
* Responsive design for desktop and mobile devices

---

## Project Structure

```text
Backend/
├── company/
├── jobs/
├── manage.py
├── requirements.txt
└── .gitignore

Frontend/
├── src/
├── public/
├── package.json
├── package-lock.json
└── vite.config.js
```

---

## Backend Setup

### 1. Create Virtual Environment

```bash
python -m venv venv
```

### 2. Activate Virtual Environment

Mac/Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database:

```sql
CREATE DATABASE job_management;
```

Update database credentials in:

```python
company/settings.py
```

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'job_management',
        'USER': 'your_postgres_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### 5. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Start Backend Server

```bash
python manage.py runserver
```

Backend URL:

```text
http://127.0.0.1:8000
```

---

## Frontend Setup

Navigate to frontend directory:

```bash
cd job-management-ui
```

Install dependencies:

```bash
npm install
```

Run development server:

```bash
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

---

## API Endpoints

| Method | Endpoint                | Description    |
| ------ | ----------------------- | -------------- |
| POST   | `/jobs/create/`         | Create Job     |
| GET    | `/jobs/`                | Get All Jobs   |
| GET    | `/jobs/<id>/`           | Get Single Job |
| POST   | `/jobs/update/<id>/`    | Update Job     |
| DELETE | `/jobs/delete/<id>/`    | Delete Job     |
| POST   | `/jobs/duplicate/<id>/` | Duplicate Job  |
| GET    | `/jobs/analytics/`      | Analytics Data |

---

## Database

PostgreSQL is used for storing:

* Job Information
* Categories
* Statuses
* Location Details
* Uploaded Images
* Analytics Data

---

## Author

Developed as a Full Stack Developer Assignment using Vue.js, Django, Django REST Framework, and PostgreSQL.
