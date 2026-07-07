# Smart NOC - Backend Network Monitoring System

## Overview

Smart NOC is a backend application built using FastAPI for monitoring system health and performing basic network diagnostics.

The project demonstrates backend API development, modular architecture, database integration, and system monitoring.

## Features

- System Health Monitoring
- Network Diagnostics
- Device Inventory
- Ping Service
- Alert Generation
- SQLite Database
- Swagger API Documentation

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Psutil
- Scapy
- Git

## Project Structure

```
app/
    routes/
    services/
    database/
    utils/

main.py
requirements.txt
README.md


## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| / | GET | Project Status |
| /health | GET | System Health |
| /ping | POST | Ping Host |
| /devices | GET | Device Inventory |
| /alerts | GET | Alert Information |
| /stats | GET | System Statistics |


## Future Improvements

- Authentication
- Docker Support
- Prometheus Integration
- Grafana Dashboard
- AI-based Network Anomaly Detection