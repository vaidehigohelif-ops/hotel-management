# Hotel Management System

A simple Flask hotel management web app for creating, viewing, and deleting hotel reservations.

## Features

- Home page with hotel details
- Reservation form
- Bookings table
- Booking status labels
- Remove reservation button
- SQLite database storage

## Tech Stack

- Python
- Flask
- SQLite
- HTML, CSS, JavaScript

## How To Run Locally

1. Install Python from https://www.python.org/downloads/
2. Open a terminal in this project folder.
3. Create a virtual environment:

```powershell
python -m venv .venv
```

4. Activate it:

```powershell
.venv\Scripts\activate
```

5. Install dependencies:

```powershell
pip install -r requirements.txt
```

6. Run the app:

```powershell
python app.py
```

7. Open the local URL shown in the terminal, usually:

```text
http://127.0.0.1:5000
```

## Notes

The local SQLite database file is ignored by Git so private booking data is not uploaded to GitHub.
