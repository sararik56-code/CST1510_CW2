<div align="center">

# CST1510_CW2 – Data Management Application

**A Python-based Streamlit application that allows users to access and work with data through a user-friendly interface.**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)
 

<img src="C:\Users\IMRAN\Pictures\Screenshots\Dashboard ss.png" alt="Dashboard screenshot" width="800">

</div>

---

## About

This project was developed as part of the CST1510 coursework. It uses Python and Streamlit to provide a user-friendly application with secure registration and login functionality.

The application uses a CSV dataset stored in the DATA folder. The data is retrieved using fetch_data.py and can be used within the application for further processing and analysis.

## Features

**Secure User Authentication** – Users can register and log in securely using bcrypt password hashing.

**Password Security** – Passwords are hashed before being stored, ensuring plain-text passwords are not saved.

**Data Fetching** – The fetch_data.py script retrieves the required dataset.

**CSV Data Storage** – The application uses CSV files to store the dataset.

**Streamlit Interface** – Provides an interactive interface for users.
## Tech Stack

| Area | Tools |
|---|---|
| Programming Language | Python 3.11 + |
| Web app | Streamlit |
| Authentication | bcrypt |
| Data Storage | CSV |
| Data handling | pandas, requests |
| AI | *(e.g. OpenAI / Gemini API)* |
| Version Control | Git and Github |

## Getting Started

**Prerequisites:** Python 3.11+, Git, and Visual Studio codes

```bash
git clone https://github.com/sararik56-code/CST1510_CW2
cd CST1510_CW2
python -m venv .venv
source .venv\Scripts\activate         
pip install -r requirements.txt
python fetch_data.py              
python load_data.py                
streamlit run main.py
```

### Configuration

API keys are stored in `.streamlit/secrets.toml`. **Never commit this file.**

```toml
API_KEY = "my-API-key"
```

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to explore, filter and chart the data.
3. Add, edit or delete records.
4. Open the **Chat AI** page to ask questions about the data.


## Project Structure

```text
CST1510_CW2/
├── main.py              # Streamlit entry point (login / home)
├── pages/
│   ├── 1_Data.py        # Data dashboard and CRUD
│   └── 2_Chat_AI.py     # AI chat assistant
├── app_model/
│   ├── db.py            # Database connection
│   ├── schema.py        # Table definitions
│   ├── users.py         # User registration and login
│   └── records.py       # CRUD functions for records
├── DATA/                # Raw data and SQLite file
├── fetch_data.py        # Downloads data from the source
├── load_data.py         # Cleans data and loads it into SQLite
├── .streamlit/
│   └── secrets.toml     # API keys (not committed)
├── requirements.txt
├── .gitignore
└── README.md
```

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- All SQL uses **parameterised queries** to prevent SQL injection.
- API keys are kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages check `st.session_state` and redirect logged-out users to the login page.


## Author

**Sara Khalifa** ·
Student ID · [GitHub](https://github.com/sararik56-code/CST1510_CW2)
Built for **CST1510**, Middlesex University.

## Acknowledgements

-Python: https://www.python.org/

Streamlit: https://docs.streamlit.io/

bcrypt: https://pypi.org/project/bcrypt/

pandas: https://pandas.pydata.org/

Generative AI: ChatGPT was used for assistance with understanding code, troubleshooting errors and preparing project documentation.
