import gspread
from oauth2client.service_account import ServiceAccountCredentials
import datetime
import tkinter as tk
from tkinter import simpledialog, messagebox
import sys

# --- CONFIGURATION ---
SHEET_NAME = "Daily Goal Tracker"  # Name of your Google Sheet
CREDENTIALS_FILE = "credentials.json"

# --- CONNECT TO GOOGLE SHEETS ---
def connect_to_sheet():
    # We define the scope: what are we allowed to do? (Manage spreadsheets and drive files)
    scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
    
    # We load the credentials we downloaded earlier
    creds = ServiceAccountCredentials.from_json_keyfile_name(CREDENTIALS_FILE, scope)
    
    # We authorize our client
    client = gspread.authorize(creds)
    
    # We open the specific sheet
    return client.open(SHEET_NAME).sheet1

# --- THE MORNING ROUTINE ---
def morning_routine(sheet):
    today = datetime.date.today().strftime("%Y-%m-%d")
    
    # Check if we already added goals for today to avoid duplicates
    # We get all values in the first column (Dates)
    dates = sheet.col_values(1)
    
    if today in dates:
        # If today is already there, do nothing (or we could just exit)
        return

    # Create a hidden main window for the popup
    root = tk.Tk()
    root.withdraw() 
    
    # Ask the user for their goals
    goals = simpledialog.askstring("Good Morning!", "What are your top 3 goals for today?\n(Be specific!)")
    
    if goals:
        # Append a new row: [Date, Goals, Completion %, Status]
        # We leave Completion and Status empty for now
        sheet.append_row([today, goals, 0, "Pending"])
        messagebox.showinfo("Saved", "Goals saved to Google Sheets. Have a productive day!")

# --- THE EVENING ROUTINE ---
def evening_routine(sheet):
    today = datetime.date.today().strftime("%Y-%m-%d")
    
    # Find today's row
    try:
        cell = sheet.find(today)
        row_number = cell.row
    except gspread.exceptions.CellNotFound:
        messagebox.showerror("Error", "Could not find an entry for today. Did you run the morning script?")
        return

    root = tk.Tk()
    root.withdraw()

    # Ask for progress
    completion = simpledialog.askinteger("Evening Check-in", "On a scale of 0 to 100, what percentage of your work is done?")
    
    if completion is not None:
        # Update the sheet (Column 3 is completion)
        sheet.update_cell(row_number, 3, completion)
        
        # --- THE 1.01% PROGRESS LOGIC ---
        # Get yesterday's data to compare
        if row_number > 2: # Ensure there is a previous row (Row 1 is headers)
            yesterday_completion = sheet.cell(row_number - 1, 3).value
            
            try:
                yesterday_val = int(yesterday_completion)
                if completion > yesterday_val:
                    improvement = completion - yesterday_val
                    msg = f"Great job! You did {improvement}% better than yesterday.\nThat's the 1% improvement we want!"
                elif completion == yesterday_val:
                    msg = "You matched yesterday's performance. Consistency is key!"
                else:
                    msg = "Slight dip from yesterday. Let's aim for 1% better tomorrow!"
            except:
                msg = "Couldn't compare with yesterday (invalid data)."
        else:
            msg = "First day recorded! Great start."

        messagebox.showinfo("Progress Report", msg)

# --- MAIN CONTROLLER ---
if __name__ == "__main__":
    try:
        sheet = connect_to_sheet()
        
        # Check system arguments to decide which mode to run
        # We will pass 'morning' or 'evening' when setting up the scheduler
        if len(sys.argv) > 1:
            mode = sys.argv[1]
            if mode == "morning":
                morning_routine(sheet)
            elif mode == "evening":
                evening_routine(sheet)
        else:
            # Default behavior if no argument is passed (useful for testing)
            print("Please run with 'morning' or 'evening' argument.")
            
    except Exception as e:
        # If something crashes (like no internet), show an error box
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("Error", str(e))