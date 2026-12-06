# Small Business Order Management System

## Project Description

The Small Business Order Management System is a Python application designed to help small businesses manage their products, customers, orders and sales efficiently.

The application provides both a Command-Line Interface (CLI) and a Graphical User Interface (GUI). It uses CSV files to store and manage data.

## Features

### Product Management
- Add, view, search, update and delete products.

### Customer Management
- Add, view, search, update and delete customers.

### Order Management
- Create and view orders.
- Update order status.
- Cancel eligible orders.
- Automatically update product stock when orders are placed.
- Restore stock when eligible orders are cancelled.

### Sales Management
- Generate daily sales summaries.
- Generate monthly sales summaries.
- Calculate total sales, completed orders and items sold.

## Technologies Used
- Python
- Tkinter
- CSV files
- Git
- GitHub

## Project Structure

```text
Small_Business_Order_Management_System/
├── cli/
│   └── cli.py
├── core/
│   ├── customers.py
│   ├── products.py
│   ├── orders.py
│   └── sales.py
├── data/
│   ├── customers.csv
│   ├── products.csv
│   └── orders.csv
├── gui/
│   └── gui.py
├── main.py
├── README.md
└── .gitignore
```

## How to Run

### Requirements

- Python 3 installed.
- Tkinter available in the Python installation.
- No additional external Python packages are required.

### Run the CLI

```bash
python main.py
```

### Run the GUI

```bash
python -m gui.gui
```

## Data Storage

The application uses CSV files to store product, customer and order information. Data can be saved and accessed when the application is run again.

## Project Purpose

This project demonstrates Python programming, modular programming, file handling, input validation, error handling and GUI development through a practical small-business management application.

## GenAI Acknowledgement

ChatGPT (OpenAI) was used to assist with preparing and improving the README file.

