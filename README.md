# CodeAlpha Secure Coding Review

## Project Overview
This project is a Secure Coding Review of a Python Flask login application developed as part of the CodeAlpha Cyber Security Internship.

## Objective
The goal of this project is to identify security vulnerabilities in an application using manual code review and static analysis, and then suggest remediation steps to improve security.

## Files Included
- `app.py` - Insecure version of the application
- `secure_app.py` - Improved secure version
- `review_report.md` - Detailed vulnerability analysis report
- `bandit_report.txt` - Static analysis output
- `screenshots/` - Project screenshots

## Tools Used
- Python
- Flask
- Bandit
- VS Code

## Vulnerabilities Identified
- Hardcoded secret key
- SQL Injection risk
- Plain text password handling
- Debug mode enabled
- Missing input validation

## Improvements Implemented
- Environment-based secret handling
- Parameterized SQL query
- Debug mode disabled
- Input validation added
- Better password field usage

## Conclusion
This project demonstrates the importance of secure coding practices in web application development and shows how small improvements can significantly reduce security risks.