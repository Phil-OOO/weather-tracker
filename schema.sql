-- schema.sql: Defines the structure of our SQLite database
-- Run this once to create the database table before starting the Flask app.
-- Usage: sqlite3 climate.db < schema.sql

-- DROP TABLE IF EXISTS lets us re-run this script cleanly during development
-- WARNING: This deletes all existing data! Remove this line in production.
DROP TABLE IF EXISTS readings;

-- CREATE TABLE defines the "readings" table with four columns:
CREATE TABLE readings (
    -- id: Auto-incrementing integer, uniquely identifies each row (PRIMARY KEY)
    id        INTEGER PRIMARY KEY AUTOINCREMENT,

    -- city: The name of the city for this reading (text, cannot be empty)
    city      TEXT    NOT NULL,

    -- temperature: The temperature value, stored as a decimal number
    temperature REAL  NOT NULL,

    -- date: Stored as TEXT in "YYYY-MM-DD" format (SQLite has no native DATE type)
    -- DEFAULT (date('now')) automatically fills in today's date if none is provided
    date      TEXT    NOT NULL DEFAULT (date('now'))
);

-- Insert a few sample rows so the chart isn't empty on first load
INSERT INTO readings (city, temperature, date) VALUES
    ('Accra',    30.5, '2024-06-01'),
    ('Accra',    31.2, '2024-06-02'),
    ('Accra',    29.8, '2024-06-03'),
    ('London',   18.0, '2024-06-01'),
    ('London',   17.5, '2024-06-02'),
    ('London',   19.1, '2024-06-03');
