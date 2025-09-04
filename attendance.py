import sqlite3
import datetime
import tkinter as tk

def attendance_window():
    window = tk.Tk()
    window.title("Attendance System")
    window.geometry("300x400")

    tk.Label(window, text="Employee ID:").pack(pady=5)
    emp_id_entry = tk.Entry(window)
    emp_id_entry.pack(pady=5)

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
        if choice == 'entry':
            entry_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            exit_time = "N/A"
        elif choice == 'exit':
            entry_time = "N/A"
            exit_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        else:
            tk.messagebox.showerror("Error", "Invalid Choice! Please enter 'Entry' or 'Exit'.")
            return
        attendace(emp_id, emp_name, entry_time, exit_time)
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

def attendace(emp_id, emp_name, choice, time):
    conn = sqlite3.connect("Attendance.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO attendance (EmpId, EmpName, Choice, Time) VALUES (?, ?, ?, ?)", (emp_id, emp_name, choice, time))
    conn.commit()
    conn.close()
    print("Attendance recorded successfully!")

def main():
    attendance_window()
    create_table()
    while True:
        choice = input("Enter Entery/Exit: ")
        if choice.lower() == "entry" :
        #print("\nAttendance System")
            emp_id = input("Enter Employee ID: ")
            emp_name = input("Enter Employee Name: ")
            time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            #exit_time = "N/A"
        elif choice.lower() == 'exit':
            emp_id = input("Enter Employee ID: ")
            emp_name = input("Enter Employee Name: ")
            time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        else:
            print("Invalid Choice!")
            continue
        
        attendace(emp_id, emp_name, choice , time)

if __name__ == "__main__":
    main()