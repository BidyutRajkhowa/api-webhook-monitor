# API Webhook Monitor and Logger

A lightweight webhook monitoring and logging application built with Python, FastAPI, and SQLite.

## 📌 Overview

This project acts as a local webhook receiver that accepts HTTP webhook events, stores the incoming JSON payloads in a SQLite database, and provides a dashboard to monitor webhook activity.

It demonstrates practical backend concepts including REST APIs, HTTP POST requests, JSON payload handling, database storage, and API monitoring.

## 🚀 Features

- Receive incoming webhook events through a REST API
- Support dynamic JSON payloads
- Store webhook data in SQLite
- Automatically generate webhook IDs
- Record webhook timestamps
- Retrieve webhook history through an API endpoint
- Monitor webhook activity through a web dashboard
- Display the total number of received webhooks
- Auto-refresh the dashboard every 5 seconds

## 🛠️ Technologies Used

- Python
- FastAPI
- SQLite
- Pydantic
- Uvicorn
- HTML/CSS

## 📂 Project Structure

```text
api-webhook-monitor/
│
├── main.py
├── requirements.txt
├── .gitignore
└── webhooks.db