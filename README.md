# Track Mate 🕒

**Track Mate** is a comprehensive activity and lifestyle logging application developed as a Class 12 Computer Science Investigatory Project (2023-24). It is designed to help users manage their time effectively, track health metrics, and improve overall productivity through a structured SQL-backed platform.

## 🚀 Key Features
Track Mate offers multiple tracking modules to help users stay organized:
- **Health & Wellness:** Calorie tracker, Hydration (water) tracker, Sleep tracker, and Health history (BMI).
- **Organization:** Task manager (pending work), Shopping list, and Medicine reminders.
- **Lifestyle:** Activity/Hobby logger and Entertainment tracker (TV, gadgets, gaming).
- **Finance:** Personal finance tracker for salary, expenditures, and savings.
- **Secure Access:** Built-in Sign-up and Login system with password validation.

## 🛠️ Technical Specifications
- **Language:** Python 3.5+
- **Database:** MySQL Server 8.0.34
- **Libraries Used:** `mysql-connector-python`, `time`

## 📋 Prerequisites
1. **MySQL:** Ensure MySQL is installed and running.
2. **Database Setup:** Create a database named `project1` in your MySQL server.
3. **Database Credentials:** Update the `host`, `username`, and `passwd` in `TrackMate.py` to match your local MySQL configuration (currently set to `root`/`root`).

## ⚙️ How to Run
1. Clone or download the project files.
2. Install the MySQL connector:
   ```bash
   pip install mysql-connector-python
3. Run the application:
    ```bash
    python TrackMate.py
4. ## 🗄️ Database Setup
Before running the application, you must set up the MySQL database. Run these commands in your MySQL Command Line Client:

1. **Create the Database:**
   ```sql
   CREATE DATABASE project1;
   USE project1;