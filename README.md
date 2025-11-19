
# E-Library Backend System

A Django REST Framework based backend for managing users, e-books, bookmarks, feedback, and sharing functionality for a digital library platform.

## Features

1. User Management
````
-> User signup & login (JWT based)
-> User preferences (e.g., dark mode)
-> List all users
````

2. E-Book Management
````
-> Add and list e-books
-> Search e-books by name, category, and tag
-> Auto-email notification to all users when a new book is added
````
3. Bookmarks
````
-> Add or remove bookmarks
-> Authenticated user-only access
````

4. Feedback
````
-> Add and update feedback for e-books
-> Authenticated user-only access
````

5. Social Sharing
````
-> Shareable link generator for reading e-books online
````

## Project Structure

````
apps/
  ├── users/
  │   ├── models.py
  │   ├── serializers.py
  │   ├── views.py
  │   └── urls.py
  ├── ebooks/
  │   ├── models.py
  │   ├── serializers.py
  │   ├── views.py
  │   └── urls.py
  └── feedbacks/
      ├── models.py
      ├── serializers.py
      ├── views.py
      └── urls.py
````


## Installation Setup

1. Clone the Repository
````
git clone <your-repo-url>
cd eLibrary
````

2.Create Virtual Environment
````
python3 -m venv .venv
source .venv/bin/activate
````

3. Install Dependencies
````
pip install -r requirements.txt
````

4. Apply Migrations
````
python manage.py makemigrations
python manage.py migrate
````

5. Run Server
````
python manage.py runserver
````

## Authentication

This project uses JWT Authentication via:

````
http://127.0.0.1:8000/api/token
http://127.0.0.1:8000/api/token/refresh/

# Instructions
  Include JWT token in header :-
   Authorization: Bearer <your-token>
````

## API Endpoints

1. Signup
````
POST http://127.0.0.1:8000/signup/
````

2. Login
````
POST http://127.0.0.1:8000/login/
````


3. List users
````
GET http://127.0.0.1:8000/users/
````

4. List and Create Ebooks
````
POST http://127.0.0.1:8000/ebooks/
GET http://127.0.0.1:8000/ebooks/
````

5. Search Ebooks
````
e.g.
    GET http://127.0.0.1:8000/ebooks/?search=Novel
    GET http://127.0.0.1:8000/ebooks/?search=Pride
    GET http://127.0.0.1:8000/ebooks/?search=motivation

 *Features*
->  Search by book name (prefix)
->  Filter by category
->  Filter by tag
-> Auto email notification to all users on book creation
````

6. Add and Delete Bookmark
````
POST http://127.0.0.1:8000/ebooks/bookmarks/
DELETE http://127.0.0.1:8000/ebooks/bookmarks/<id>
````

7. Add and Edit Feedbacks
````
POST http://127.0.0.1:8000/feedbacks/
PUT http://127.0.0.1:8000/feedbacks/<id>/
````

8. Share E-book link
````
GET /ebooks/share/<pk>/
````


### Tech Stack
````
Python 3.12

Django 5

Django REST Framework

JWT Authentication

SQLite

SMTP for sending email notifications
````