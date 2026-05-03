# Secure Coding Review Report

## Project Title
Secure Coding Review of a Python Flask Login Application

## Objective
The purpose of this project is to review a sample Python Flask application and identify security vulnerabilities using manual inspection and static analysis.

## Application Reviewed
A basic login application developed using Python Flask and SQLite.

## Tools Used
- Python
- Flask
- Bandit
- VS Code

## Vulnerabilities Identified

### 1. Hardcoded Secret Key
**Issue:**  
The Flask application uses a hardcoded secret key:
```python
app.secret_key = "123456"




## Before and After Improvements

### Insecure Version
- Hardcoded secret key
- SQL query built using string formatting
- Debug mode enabled
- No input validation
- Password field exposed as plain text input

### Improved Version
- Secret key moved to environment-based configuration
- Parameterized SQL query used
- Debug mode disabled
- Basic input validation added
- Password field changed to secure password input