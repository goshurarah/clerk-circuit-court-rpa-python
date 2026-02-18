# Clerk Circuit Court RPA Python

This project is a Python-based Robotic Process Automation (RPA) bot designed to automate the scraping of case data from the Duval County Clerk of Courts website and export it to a CSV file.

## 🚀 Features

- **Automated Data Scraping:** Automatically performs searches and scrapes case data from the Duval County Clerk of Courts website.
- **CSV Export:** Saves the scraped data into a well-structured CSV file.
- **Organized Logging:** Keeps a detailed log of all actions, with automatic log rotation.
- **Configuration Management:** Uses a `config.py` file to manage settings and credentials.
- **Debugging Screenshots:** Captures screenshots during the process for debugging purposes.

## 📂 Project Structure

```
.
├── app/
│   ├── bot.py              # Main application logic
│   ├── config.py           # Configuration settings
│   ├── file_utils.py       # File utility functions for CSV export
│   ├── log_setup.py        # Logging setup
│   ├── scraper.py          # Selenium automation and scraping script
│   └── screenshot.py       # Screenshot utility functions for debugging
├── requirements.txt    # Project dependencies
├── .env.example        # Example environment variables
├── README.md           # Project documentation
```

## 📦 Installation

1.  **Clone the repository:**

```bash
git clone https://github.com/your-username/clerk-circuit-court-rpa-python.git
cd clerk-circuit-court-rpa-python
```

2.  **Create and activate a virtual environment:**

```bash
python -m venv .venv

# On Windows
.venv\Scripts\activate

# On macOS/Linux
source .venv/bin/activate
```

3.  **Install the dependencies:**

```bash
pip install -r requirements.txt
```

## ⚙️ Configuration

1.  **Create a `.env` file** in the root of the project by copying the `.env.example` file.
2.  **Add the necessary variables** to the `.env` file.

## ▶️ Usage

1.  **Run the bot:**

```bash
cd app
python bot.py
```

The bot will:
- Launch a new Chrome browser window.
- Navigate to the Duval County Clerk of Courts website.
- Perform a search with the specified criteria.
- Scrape the case data from the search results.
- Save the data to a `data/cases.csv` file.
- Take screenshots for debugging purposes, stored in the `logs/screenshots` directory.
