# Web Automation Bot

A Python-based browser automation tool that processes structured input data to automate repetitive web workflows such as form submission, bulk data entry, and operational tasks.

---

## Overview

This project demonstrates how to automate real user actions in a browser using structured data.  
The bot reads input from a CSV file, fills a web form, submits it, and records the result for each entry.

It is designed to replicate real-world automation scenarios where manual, repetitive work can be handled programmatically.

---

## Features

- Batch form submission from CSV input  
- Automated browser interaction using Selenium  
- Per-row success and failure handling  
- Execution continues even if some rows fail  
- Result logging with timestamps  
- Automatic screenshot capture on failure  

---

## Project Structure

```
web-automation-bot/
├── main.py
├── input_data.csv
├── results.csv        # generated after execution
├── screenshots/       # generated on failure
├── requirements.txt
└── README.md
```

---

## Installation

Install dependencies:

```bash
py -3.13 -m pip install -r requirements.txt
```

---

## Usage

Run the script:

```bash
py -3.13 main.py
```

---

## Input

The script expects a CSV file named `input_data.csv` with the following format:

```csv
name,email,message
Mahmoud,mahmoud@example.com,Hello this is an automation test
Sara,sara@example.com,Testing web automation with Python
Omar,omar@example.com,Submitting forms automatically
```

---

## Output

### results.csv

Generated after execution and contains:

- name  
- email  
- message  
- status (success / failed)  
- error message (if any)  
- timestamp  

---

### screenshots/

Created automatically if a failure occurs.  
Each failed attempt is saved as a screenshot for debugging.

---

## How It Works

1. Reads input rows from CSV  
2. Opens the target web form  
3. Fills fields using row data  
4. Submits the form  
5. Logs the result  
6. Repeats for all rows  

---

## Use Cases

- Automating repetitive form submissions  
- Bulk data entry into internal systems  
- Testing form behavior with multiple inputs  
- Replacing manual operational workflows  

---

## Tech Stack

- Python  
- Selenium  
- CSV processing  
