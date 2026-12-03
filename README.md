# Selenium Python Automation

A beginner-friendly UI automation framework using **Python, Selenium 4, PyTest and Page Object Model (POM)**. The tests use the public SauceDemo demo application.

## What is covered
- Valid and invalid login
- Product page visibility
- Add product to cart
- Cart item verification
- Reusable page classes and pytest fixtures

## Project structure
```text
selenium-python-automation/
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   └── cart_page.py
├── tests/
│   ├── test_login.py
│   └── test_cart.py
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Setup
Requires Python 3.10+ and Google Chrome.

```bash
python -m venv venv
```

Windows:
```bash
venv\\Scripts\\activate
```

macOS/Linux:
```bash
source venv/bin/activate
```

Install dependencies and run tests:
```bash
pip install -r requirements.txt
pytest -v
```

Selenium Manager in Selenium 4 normally manages the compatible browser driver automatically.

## Demo credentials
- URL: https://www.saucedemo.com/
- Username: standard_user
- Password: secret_sauce

## Notes
This is a practice project against a demo website, not a production system. Run the tests yourself and review the results before listing execution results on your resume.