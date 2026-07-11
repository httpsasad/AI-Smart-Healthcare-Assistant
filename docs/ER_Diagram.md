# Entity-Relationship (ER) Diagram 🗄️

This document details the database schema and Entity-Relationship (ER) model of the SQLite database used in the **AI Smart Healthcare Assistant**.

---

## 1. ER Diagram (Mermaid)

```mermaid
erDiagram
    USERS ||--o{ PREDICTION_HISTORY : "performs"
    USERS ||--o{ CHAT_HISTORY : "initiates"
    USERS ||--o{ APPOINTMENT_REMINDERS : "schedules"
    USERS ||--o{ FEEDBACK : "submits"

    USERS {
        int id PK "AUTOINCREMENT"
        string username UQ "NOT NULL"
        string email UQ "NOT NULL"
        string password_hash "NOT NULL"
        int is_admin "DEFAULT 0"
        timestamp created_at "DEFAULT CURRENT_TIMESTAMP"
    }

    PREDICTION_HISTORY {
        int id PK "AUTOINCREMENT"
        int user_id FK "NOT NULL"
        string symptoms "NOT NULL"
        string predicted_disease "NOT NULL"
        float confidence_score "NOT NULL"
        string risk_level "NOT NULL"
        string recommendations "NULL"
        timestamp date_time "DEFAULT CURRENT_TIMESTAMP"
    }

    CHAT_HISTORY {
        int id PK "AUTOINCREMENT"
        int user_id FK "NOT NULL"
        string role "NOT NULL (user / assistant)"
        string message "NOT NULL"
        timestamp date_time "DEFAULT CURRENT_TIMESTAMP"
    }

    APPOINTMENT_REMINDERS {
        int id PK "AUTOINCREMENT"
        int user_id FK "NOT NULL"
        string doctor_name "NOT NULL"
        string appointment_date "NOT NULL (YYYY-MM-DD)"
        string appointment_time "NOT NULL (HH:MM)"
        string notes "NULL"
        timestamp created_at "DEFAULT CURRENT_TIMESTAMP"
    }

    FEEDBACK {
        int id PK "AUTOINCREMENT"
        int user_id FK "NOT NULL"
        int rating "NOT NULL (1 - 5)"
        string comments "NULL"
        timestamp date_time "DEFAULT CURRENT_TIMESTAMP"
    }

    SYSTEM_LOGS {
        int id PK "AUTOINCREMENT"
        string level "NOT NULL (INFO / WARNING / ERROR)"
        string message "NOT NULL"
        timestamp timestamp "DEFAULT CURRENT_TIMESTAMP"
    }
```

---

## 2. Table Cardinalities & Relations
1. **USERS to PREDICTION_HISTORY (`1 to Many`)**:
   * A user can perform multiple symptom checks and record multiple prediction entries over time.
   * Each prediction log must belong to exactly one user.

2. **USERS to CHAT_HISTORY (`1 to Many`)**:
   * A user can exchange multiple chat messages with the AI Medical Chatbot.
   * Each chat line is saved separately and associated with the user's account for history persistence.

3. **USERS to APPOINTMENT_REMINDERS (`1 to Many`)**:
   * A user can schedule multiple future doctor appointments.
   * Each reminder entry belongs to a single registered patient account.

4. **USERS to FEEDBACK (`1 to Many`)**:
   * A user can submit feedback ratings and reviews multiple times.
   * Each feedback row is linked back to the user who wrote it.

5. **SYSTEM_LOGS (`Standalone Table`)**:
   * There are no relational linkages to this table. It operates independently to capture server processes, authentication attempts, errors, and system logs.
