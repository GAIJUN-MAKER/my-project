from tkinter import *

class Employee:
    def __init__(self, name, emp_id, salary):
        self.__name = name
        self.__emp_id = emp_id
        self.__salary = salary
    def get_name(self):
        return self.__name
    def get_salary(self):
        return self.__salary
    def set_salary(self, amount):
        if amount > 0:
            self.__salary = amount
        else:
            print('Salary must be positive!')
    def calculate_bonus(self):
        raise NotImplementedError('Subclass must implement this method')

class Manager(Employee):
    def calculate_bonus(self):
        return self.get_salary() * 0.20

class Developer(Employee):
    def calculate_bonus(self):
        return self.get_salary() * 0.10

class Intern(Employee):
    def calculate_bonus(self):
        return 500


class EmployeeScheduleApp:
    def __init__(self):
        self.root = Tk()
        self.root.title("Employee Bonus Schedule")

        
        outer_frame = Frame(self.root)
        outer_frame.pack(fill=BOTH, expand=True)

        self.canvas = Canvas(outer_frame, width=1600, height=330, bg="white")
        self.canvas.pack(side=LEFT, fill=BOTH, expand=True)

        scrollbar = Scrollbar(outer_frame, orient=VERTICAL, command=self.canvas.yview)
        scrollbar.pack(side=RIGHT, fill=Y)

        self.canvas.configure(yscrollcommand=scrollbar.set)
        self.canvas.bind('<Configure>', lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

       
        self.inner_frame = Frame(self.canvas, bg="white")
        self.canvas.create_window((0, 0), window=self.inner_frame, anchor="nw")

       
        self.employees = [
            {
                'name': Manager("Alice", 101, 80000),
                'start': '09:00 AM',
                'end': '05:00 PM',
                'task': 'Team meeting, reports, client calls'
            },
            {
                'name': Developer("Bob", 102, 60000),
                'start': '10:00 AM',
                'end': '06:00 PM',
                'task': 'Develop new features, fix bugs'
            },
            {
                'name': Intern("Charlie", 103, 20000),
                'start': '08:00 AM',
                'end': '02:00 PM',
                'task': 'Check shelves for item availability'
            }
        ]

        self.draw_schedule()
        self.draw_today_work()

        self.root.mainloop()


    def draw_schedule(self):
        for widget in self.inner_frame.winfo_children():
            widget.destroy()

        Label(self.inner_frame, text="Employee Work Schedule",
              font=("Arial", 18, "bold"), bg="white").grid(row=0, column=0, columnspan=8, pady=10)

        headers = ["Name", "Role", "Salary", "Bonus", "Start", "End", "Task", "Edit"]
        for col, header in enumerate(headers):
            Label(self.inner_frame, text=header, font=("Arial", 12, "bold"),
                  bg="white").grid(row=1, column=col, padx=20)

        for row, emp in enumerate(self.employees):
            emp_obj = emp['name']
            role = type(emp_obj).__name__

            bonus = emp_obj.calculate_bonus()

            data = [
                emp_obj.get_name(),
                role,
                f"{emp_obj.get_salary():,.0f}",
                f"{bonus:,.0f}",
                emp['start'],
                emp['end'],
                emp['task']
            ]

            for col, value in enumerate(data):
                Label(self.inner_frame, text=value, font=("Arial", 10),
                      bg="white", wraplength=250).grid(row=row + 2, column=col, pady=8)

           
            Button(self.inner_frame, text="Edit",
                   command=lambda r=row: self.edit_task_window(r)).grid(row=row + 2, column=7)


   
    def edit_task_window(self, index):
        popup = Toplevel(self.root)
        popup.title("Edit Task")
        popup.geometry("400x250")

        Label(popup, text=f"Edit Tasks for {self.employees[index]['name'].get_name()}",
              font=("Arial", 14, "bold")).pack(pady=10)

        text_box = Text(popup, width=45, height=5, font=("Arial", 12))
        text_box.pack(pady=10)

        
        text_box.insert(END, self.employees[index]['task'])

        def save_task():
            new_text = text_box.get("1.0", END).strip()
            self.employees[index]['task'] = new_text
            popup.destroy()
            self.draw_schedule()  

        Button(popup, text="Save", font=("Arial", 12, "bold"),
               command=save_task).pack(pady=10)


    
    def draw_today_work(self):
        Frame(self.root, height=2, bd=1, relief=SUNKEN).pack(fill=X, padx=10, pady=10)

        today_frame = Frame(self.root, bg="white")
        today_frame.pack(fill=X)

        Label(today_frame, text="Today's Work", font=("Arial", 16, "bold"),
              bg="white").pack(anchor="w", padx=20, pady=5)

        tasks_today = [
            "- Check what is happening in the stock market",
            "- Review important emails",
            "- Backup project files",
            "- Ensure all meeting notes are updated",
            "- Prepare weekly performance summary"
        ]

        for task in tasks_today:
            Label(today_frame, text=task, font=("Arial", 12),
                  bg="white").pack(anchor="w", padx=40)


EmployeeScheduleApp()
