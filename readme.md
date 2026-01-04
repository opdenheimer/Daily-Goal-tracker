# Daily Goal Tracker (Kaizen Bot) 🚀

A Python-based automation tool designed to foster the habit of continuous improvement (Kaizen). It acts as a digital accountability partner, prompting you for daily goals at startup and tracking your completion progress every evening, saving all data to the cloud for long-term analysis.

## 📌 Features

* **Morning Trigger:** Automatically pops up at system startup to ask: *"What are your top 3 goals today?"*
* **Evening Check-in:** Runs automatically at 6:00 PM to ask for a completion percentage (0-100%).
* **The 1.01% Logic:** Compares your current progress with yesterday's performance to encourage small, consistent improvements.
* **Cloud Storage:** All data is securely stored in Google Sheets using the Google Sheets API.
* **Smart Logging:** Prevents duplicate entries if the script runs multiple times in one day.

## 🏗 Architecture

The system consists of three main components:

1.  **The Client (Local Machine):**
    * **Python Script (`tracker.py`):** The core logic engine.
    * **Tkinter:** Provides the Graphical User Interface (GUI) for popups.
    * **Task Scheduler (Windows) / Cron (Linux):** Handles the automation triggers.

2.  **The Bridge (API):**
    * **Service Account:** A Google Cloud "Robot" identity that authenticates securely without user interaction.

3.  **The Database (Cloud):**
    * **Google Sheets:** Acts as the backend database, storing Dates, Goals, Completion %, and Status.

## 🛠 Prerequisites

* Python 3.8+
* A Google Cloud Platform (GCP) Account
* Internet connection

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone [https://github.com/opdenheimer/Daily-Goal-tracker.git](https://github.com/opdenheimer/Daily-Goal-tracker.git)
cd Daily-Goal-tracker
### 2. Set up Virtual Environment
It is recommended to use a virtual environment to manage dependencies.

# Windows
python -m venv env
.\env\Scripts\activate

# Mac/Linux
python3 -m venv env
source env/bin/activate

3. Install Dependencies

pip install gspread oauth2client

4. Google Cloud Configuration (Crucial Step)
To enable the script to talk to Google Sheets, you need a Service Account Key.

Go to the Google Cloud Console.

Create a new project and enable the Google Sheets API and Google Drive API.

Create a Service Account (Role: Project > Editor).

Generate a JSON Key for this account.

Rename the file to credentials.json and place it in the root folder of this project.

Security Note: credentials.json is git-ignored to protect your secrets.

Open the JSON file, copy the client_email, and Share your target Google Sheet with that email (give Editor access).

5. Sheet Preparation
Create a Google Sheet named "Daily Goals" and set the first row (Header) exactly as follows: | A | B | C | D | | :--- | :--- | :--- | :--- | | Date | Goals | Completion (%) | Status |

🤖 Automation Setup
The script requires arguments to know which routine to run.

Windows (Task Scheduler)
Morning Task:

Trigger: At log on.

Program: Path to ...\env\Scripts\pythonw.exe

Arguments: tracker.py morning

Start in: Path to project folder.

Evening Task:

Trigger: Daily at 6:00 PM.

Program: Path to ...\env\Scripts\pythonw.exe

Arguments: tracker.py evening

Start in: Path to project folder.

📄 License
This project is open-source. Feel free to use and modify.