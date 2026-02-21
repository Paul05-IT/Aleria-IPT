# Aleria Library Management System

**Student:** Paul Charles P. Aleria  
**Course:** BSIT-3B7  
**Date:** February 2, 2024

## Features
- Library Management
- Author Management
- Book Management (with ISBN)
- Member Management
- Borrow/Return System
- Full CRUD Operations

## Quick Start
```bash
python -m pip install django
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Visit: http://127.0.0.1:8000/

## Models
- Library (library_id, library_name, address)
- Author (author_id, author_name)
- Book (book_id, title, isbn, author FK, library FK)
- Member (member_id, name, contact_no)
- Borrow (borrow_id, borrow_date, return_date, member FK, book FK)
