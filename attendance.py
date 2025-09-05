import sqlite3
import datetime
import tkinter as tk
from tkinter import messagebox


def attendance_window():
    window = tk.Tk()
    window.title("Attendance System")
    window.geometry("300x300")

    tk.Label(window, text="Employee ID:").pack(pady=10)
    emp_id_entry = tk.Entry(window)
    emp_id_entry.pack(pady=10)

    tk.Label(window, text="Employee Name:").pack(pady=5)
    emp_name_entry = tk.Entry(window)
    emp_name_entry.pack(pady=5)

    tk.Label(window, text="Entry/Exit:").pack(pady=5)
    choice_entry = tk.Entry(window)
    choice_entry.pack(pady=5)

    def submit():
        emp_id = emp_id_entry.get()
        emp_name = emp_name_entry.get()
        choice = choice_entry.get().lower()


        check = cursor.execute("""SELECT 1 FROM attendance
                        WHERE emp_id = %s AND choice = 'entry' AND DATE(time) = %s
    LIMIT 1;
""", (emp_id, exit_date))

        if choice == 'entry':
            conn = sqlite3.connect("Attendance.db")
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM attendance WHERE EmpId = ? AND Time IS NOT NULL", (emp_id,))
            record = cursor.fetchone()
            if not emp_id or not emp_name:
                tk.messagebox.showerror("Error", "Employee ID and Name cannot be empty for Entry!")
                return
            elif record is not None:
                tk.messagebox.showerror("Info","Employee has already logged in")
                #exit_time = "N/A"
            else:
                time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                cursor.execute("INSERT INTO attendance (EmpId, EmpName, Choice, Time) VALUES (?, ?, ?, ?)", (emp_id, emp_name, choice, time))
                conn.commit()
                conn.close()


        elif check.fetchone():
            # Valid exit — entry exists
            messagebox.showinfo("Logout Successful")
        else:
            # Invalid exit — no entry found
            raise Exception("Cannot exit without entry on this date.")
            return

        
        
        attendance(emp_id, emp_name, choice, time)
        tk.messagebox.showinfo("Success", "Attendance recorded successfully!")
        window.destroy()

    tk.Button(window, text="Submit", command=submit).pack(pady=20)
    window.mainloop()

def create_table():
    conn = sqlite3.connect("Attendance.db")
    cursor = conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS attendance (
                        slno INTEGER PRIMARY KEY AUTOINCREMENT,
                        EmpId VARCHAR(20) NOT NULL,                     
                        EmpName TEXT NOT NULL,
                        Choice TEXT NOT NULL,
                        Time TEXT NOT NULL
                    )""")
    conn.commit()
    conn.close()

def attendance(emp_id, emp_name, choice,time):
    conn = sqlite3.connect("Attendance.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO attendance (EmpId, EmpName, Choice, Time) VALUES (?, ?, ?, ?)", (emp_id, emp_name, choice, time))
    conn.commit()
    conn.close()
    print("Attendance recorded successfully!")

def main():
    attendance_window()
    create_table()
    

if __name__ == "__main__":
    main()