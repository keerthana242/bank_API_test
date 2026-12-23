# bank_API_test
# API Testing Automation

## Project Overview

This project automates **REST API testing** using **Python, Requests, and Pytest**.

The framework performs API operations such as **GET, POST, PUT, and DELETE** to verify API functionality and validate HTTP response status codes.

The project uses Pytest to execute test cases and generate test reports.

---

## Tools Used

- Python
- Requests Library
- Pytest
- Pytest HTML
- JSONPlaceholder (REST API)

---

## API Used

**Base URL:**

`https://jsonplaceholder.typicode.com/posts/`

---

## API Operations Tested

### 1. GET Request
- Retrieves an existing post from the API.
- Validates the response status code (200).

### 2. POST Request
- Creates a new post using JSON data.
- Validates the response status code (201).

### 3. PUT Request
- Updates an existing post.
- Validates the response status code (200).

### 4. DELETE Request
- Deletes an existing post.
- Validates the response status code (200).

---

## Project Structure

```text
API_Testing/
│
├── api_get.py
├── api_post.py
├── api_testing.py
├── README.md
└── api_report.html
```

---

## Installation

Install the required Python libraries:

```bash
pip install requests pytest pytest-html
```

---

## How to Run the Tests

Execute all API test cases using:

```bash
python -m pytest api_testing.py -v -s
```

---

## Generate HTML Report

To generate an HTML test report, execute:

```bash
python -m pytest api_testing.py -v -s --html=api_report.html --self-contained-html
```

Open `api_report.html` in a browser to view the test execution results.

---

## Expected Results

- GET Request – 200 OK
- POST Request – 201 Created
- PUT Request – 200 OK
- DELETE Request – 200 OK

---

## Key Learning Outcomes

- Understanding REST API concepts.
- Performing CRUD operations using Python Requests.
- Automating API test cases using Pytest.
- Validating HTTP status codes and JSON responses.
- Generating HTML test execution reports.
