# ASAN Automobile Showroom Management System

# ASAN Automobile Showroom Management System

ASAN is a desktop-based automobile showroom management project created in 2022 as a Class 12 CBSE Computer Science project.

The main purpose of this project was to learn how Python can be connected with MySQL and used to create a graphical application for managing showroom records.

## Project Overview

The application provides different sections for managing:

- Customers
- Staff members
- Cars

It also contains a basic login and registration interface.

The project was developed as a school-level learning project and is not intended to be used as a production application.

## Features

The application includes:

- User registration
- User login
- Customer management
- Staff management
- Car management
- Add new records
- Search for records
- Update records
- Delete records
- Input validation messages
- MySQL database connection
- Automatic creation of database tables

## Technologies Used

- Python
- Tkinter
- MySQL
- MySQL Connector for Python

## Database Tables

The project uses three main MySQL tables.

### Customer Table

Stores information such as:

- Customer ID
- Customer name
- Phone number
- Email address
- Address
- Car model

### Admin Table

Stores information about staff members:

- Employee ID
- Name
- Age
- Hiring date
- Designation

### Cars Table

Stores information about cars:

- Car ID
- Company
- Model
- Type
- Number of units sold
- Price

## Project File

The main Python program is:

```text
ASAN (2).py

## Requirements

- Python 3
- MySQL Server
- `mysql-connector-python`

Install the connector if needed:

```powershell
pip install mysql-connector-python
```

## MySQL Setup

Start MySQL first. The app connects with:

```text
host: localhost
user: root
database: azhar
```

The default password in the app is `root`. To use another password without editing the file, set it before running:

```powershell
$env:ASAN_DB_PASSWORD = "your_password"
```

The app creates the `azhar` database and required tables automatically when it starts.

## Run

From this folder:

```powershell
python ".\ASAN (2).py"
```

If the app cannot connect, check that MySQL is running and that the password is correct.
