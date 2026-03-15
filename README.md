# Healthy Habit Tracker

A console-based Healthy Habit Tracker application built with Python using Object-Oriented Programming.

## Features

- **User Management** – Register, login, logout with unique email/username validation and password hashing
- **Habit Tracking** – Create, view, delete habits with Daily/Weekly/Monthly frequency
- **Habit Logs** – Log daily completions with optional notes, view history
- **Analytics** – Completion rate and streak tracking per habit
- **Friendships** – Add friends and view your friends list

## ER Diagram

```mermaid
erDiagram
    USERS {
        int UserID PK "AUTO_INCREMENT"
        varchar Username "UNIQUE NOT NULL"
        varchar Email "UNIQUE NOT NULL"
        varchar PasswordHash "NOT NULL"
    }

    HABITS {
        int HabitID PK "AUTO_INCREMENT"
        int UserID FK "References Users"
        varchar HabitName "NOT NULL"
        varchar Frequency "NOT NULL"
        boolean CompletionStatus "DEFAULT 0"
        timestamp CreatedAt "DEFAULT CURRENT_TIMESTAMP"
    }

    HABIT_LOGS {
        int LogID PK "AUTO_INCREMENT"
        int HabitID FK "References Habits"
        date LogDate "NOT NULL"
        boolean Completed "DEFAULT 0"
        text Notes "Optional"
    }

    FRIENDSHIPS {
        int FriendshipID PK "AUTO_INCREMENT"
        int UserID1 FK "References Users"
        int UserID2 FK "References Users"
        timestamp Since "DEFAULT CURRENT_TIMESTAMP"
    }

    USERS ||--o{ HABITS : "creates"
    USERS ||--o{ FRIENDSHIPS : "has"
    HABITS ||--o{ HABIT_LOGS : "tracks"
```

## SQL Schema

```sql
CREATE TABLE Users (
    UserID INT PRIMARY KEY AUTO_INCREMENT,
    Username VARCHAR(50) UNIQUE NOT NULL,
    Email VARCHAR(100) UNIQUE NOT NULL,
    PasswordHash VARCHAR(100) NOT NULL
);

CREATE TABLE Habits (
    HabitID INT PRIMARY KEY AUTO_INCREMENT,
    UserID INT,
    HabitName VARCHAR(100) NOT NULL,
    Frequency VARCHAR(20) NOT NULL,
    CompletionStatus BOOLEAN DEFAULT 0,
    CreatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (UserID) REFERENCES Users(UserID)
);

CREATE TABLE HabitLogs (
    LogID INT PRIMARY KEY AUTO_INCREMENT,
    HabitID INT,
    LogDate DATE NOT NULL,
    Completed BOOLEAN DEFAULT 0,
    Notes TEXT,
    FOREIGN KEY (HabitID) REFERENCES Habits(HabitID)
);

CREATE TABLE Friendships (
    FriendshipID INT PRIMARY KEY AUTO_INCREMENT,
    UserID1 INT,
    UserID2 INT,
    Since TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (UserID1) REFERENCES Users(UserID),
    FOREIGN KEY (UserID2) REFERENCES Users(UserID)
);
```

## How to Run

```
python main.py
```

## Project Structure

```
Habit_Tracker/
├── tracker.py   # OOP classes - User, Habit, HabitLog, Friendship
├── main.py      # Menu-driven console application
└── README.md
```
