# Library Management System 

This project is a terminal based Library Management System developed using Python and the **asyncio** library. It demonstrates how asynchronous programming can be used to handle multiple operations efficiently while providing an interactive command line interface for users.

Unlike web based APIs, this system allows direct user interaction through a menu driven interface, where users can manage books in real time.

---

## Features

* Add new books to the library
* View all books with availability status
* Search books by title
* Borrow books using their ID
* Return borrowed books
* Input validation and error handling
* Concurrency safe operations using async locks

---

## Technologies Used

* Python
* Asyncio (asynchronous programming)

---

## How to Run the Project

1. Ensure Python is installed on your system

2. Run the program in the terminal:

   ```
   python ibahmain.py
   ```

3. Follow the on screen menu to interact with the system

---

## Menu Options

```
1. Add Book
2. View Books
3. Search Book
4. Borrow Book
5. Return Book
6. Exit
```

Users can continuously perform operations until they choose to exit the system.

---

## System Structure

The system is built using an object-oriented approach:

* **Library Class**: Handles all book operations
* **Async Functions**: Enable efficient execution of tasks
* **Lock Mechanism**: Prevents conflicts when multiple operations occur

---

## Data Structure

Each book contains the following attributes:

* id (integer)
* title (string)
* author (string)
* genre (string)
* available (boolean)

---

## How It Works

The application uses asynchronous functions (`async` and `await`) to process operations efficiently. A locking mechanism (`asyncio.Lock`) ensures that actions such as borrowing and returning books are handled safely without data conflicts.

User inputs are validated to prevent invalid entries, and exception handling is implemented to avoid system crashes.

---

## Limitations

* Data is stored in memory (resets when program stops)
* No database integration
* No authentication system
* Runs only in terminal (no graphical interface)

---

## Summary

This project demonstrates how asynchronous programming, combined with proper validation and structured design, can be used to build a reliable and efficient library management system. It simulates real-world system behavior while maintaining simplicity and usability.

---
