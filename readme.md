# Library Management API System

This project is a Library Management API developed using FastAPI. The system is designed to simulate a digital library where users can manage book records through various operations such as adding, searching, borrowing, and returning books.

---

## Project Description

The API provides a structured way to handle book-related data using HTTP requests and JSON responses. It is built following RESTful principles and uses asynchronous programming to improve performance when handling multiple requests.

All data is stored in memory during runtime, allowing for fast processing and simplified implementation.

---

## Core Features

- Create new book records  
- Retrieve all books in the system  
- Search for books using keywords  
- Filter books by title, author, or genre  
- Display only available books  
- Borrow books using either ID or title  
- Return borrowed books  
- View overdue books (demo)  
- Perform quick search using query input  

---

## Technologies Used

- Python  
- FastAPI  
- Uvicorn  
- Pydantic  

---

## How to Run the Application

1. Install required dependencies:
   pip install fastapi uvicorn  

2. Start the server:
   python -m uvicorn juliemain:app --reload  

3. Open your browser and navigate to:
   http://127.0.0.1:8000/docs  

---

## API Endpoints Overview

| Method | Endpoint    | Description |
|--------|------------|------------|
| GET    | /          | View available books |
| GET    | /books     | Retrieve or filter books |
| GET    | /available | Display available books |
| POST   | /books     | Add new book |
| POST   | /borrow    | Borrow book |
| POST   | /return    | Return book |
| GET    | /search    | Search books by keyword |
| GET    | /overdue   | Show overdue books |

---

## Data Representation

Each book stored in the system contains the following attributes:

- **id** – unique identifier  
- **title** – name of the book  
- **author** – author of the book  
- **genre** – category or type  
- **available** – indicates if the book can be borrowed  

---

## Limitations

- Data is temporary and resets when the server stops  
- No authentication or user roles  
- No database integration  

---

## Conclusion

This project demonstrates how APIs can be used to efficiently manage data and automate processes in a library system. It also highlights the use of asynchronous programming and structured API design.