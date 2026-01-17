# Personal Finance Tracker

Personal Finance Tracker is a Python-based command-line application designed to help individuals manage their income and expenses in a simple yet effective way. It allows you to record transactions, generate summaries, visualize spending patterns, and persist data using both Pickle serialization and a MySQL database. This project is ideal for learners exploring Python, databases, and data visualization.

## Features
- Add transactions with ID, amount, category, date, description, and type (income/expense).
- Display all transactions in a clean format.
- Generate a summary showing total income, total expenses, and balance.
- Visualize expenses by category using a pie chart.
- Compare income vs expenses with a bar graph.
- Save and load transactions using Pickle.
- Upload and retrieve transactions from a MySQL database.

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/personal-finance-tracker.git
   cd personal-finance-tracker


- Install dependencies:
pip install pymysql matplotlib
- Set up MySQL:
CREATE DATABASE Ftracker;
USE Ftracker;
CREATE TABLE transaction (
  id VARCHAR(50) PRIMARY KEY,
  amt DECIMAL(12,2),
  cat VARCHAR(100),
  date VARCHAR(20),
  `desc` VARCHAR(255),
  type ENUM('income','expense')
);
UsageRun the script:

python finance_tracker.py


Follow the menu to add transactions, view summaries, generate charts, or save/load data.Technologies Used- Python 3
- PyMySQL
- Matplotlib
- Pickle