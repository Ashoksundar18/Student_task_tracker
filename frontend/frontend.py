import tkinter as tk
from tkinter import ttk, messagebox


class Dashboard:

    def __init__(self, root):
        self.root = root
        self.root.title("Student Task Tracker")
        self.root.geometry("1100x650")
        self.root.configure(bg="#F4F6F9")

        # Sidebar
        sidebar = tk.Frame(root, bg="#1E293B", width=220)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar,
            text="STUDENT TRACKER",
            font=("Arial", 17, "bold"),
            bg="#1E293B",
            fg="white"
        ).pack(pady=30)

        buttons = ["Dashboard", "All Tasks", "Pending", "Completed"]

        for button in buttons:
            tk.Button(
                sidebar,
                text=button,
                font=("Arial", 12),
                bg="#334155",
                fg="white",
                activebackground="#475569",
                activeforeground="white",
                bd=0,
                width=20,
                pady=12
            ).pack(pady=7)

        # Main Content
        main = tk.Frame(root, bg="#F4F6F9")
        main.pack(side="left", fill="both", expand=True, padx=25, pady=20)

        # Heading
        tk.Label(
            main,
            text="Dashboard",
            font=("Arial", 25, "bold"),
            bg="#F4F6F9",
            fg="#1E293B"
        ).pack(anchor="w")

        tk.Label(
            main,
            text="Manage your daily academic tasks",
            font=("Arial", 11),
            bg="#F4F6F9",
            fg="gray"
        ).pack(anchor="w", pady=5)

        # Dashboard Cards
        cards = tk.Frame(main, bg="#F4F6F9")
        cards.pack(fill="x", pady=25)

        self.total_label = self.create_card(cards, "Total Tasks", "0")
        self.pending_label = self.create_card(cards, "Pending", "0")
        self.completed_label = self.create_card(cards, "Completed", "0")

        # Search
        search_frame = tk.Frame(main, bg="#F4F6F9")
        search_frame.pack(fill="x", pady=10)

        self.search_entry = tk.Entry(
            search_frame,
            font=("Arial", 12),
            width=35
        )
        self.search_entry.pack(side="left", padx=5, ipady=7)

        tk.Button(
            search_frame,
            text="Search",
            bg="#2563EB",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.search_task
        ).pack(side="left", padx=5, ipadx=10, ipady=5)

        tk.Button(
            search_frame,
            text="+ Add Task",
            bg="#16A34A",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.add_task_window
        ).pack(side="right", ipadx=10, ipady=5)

        # Task Table
        table_frame = tk.Frame(main)
        table_frame.pack(fill="both", expand=True, pady=15)

        columns = ("ID", "Task", "Priority", "Due Date", "Status")

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(col, anchor="center", width=120)

        self.table.pack(fill="both", expand=True)

        # Action Buttons
        action_frame = tk.Frame(main, bg="#F4F6F9")
        action_frame.pack(fill="x", pady=10)

        tk.Button(
            action_frame,
            text="Mark Complete",
            bg="#2563EB",
            fg="white",
            command=self.complete_task
        ).pack(side="left", padx=5, ipadx=10, ipady=5)

        tk.Button(
            action_frame,
            text="Delete Task",
            bg="#DC2626",
            fg="white",
            command=self.delete_task
        ).pack(side="left", padx=5, ipadx=10, ipady=5)

        self.task_id = 1

    # Dashboard Cards
    def create_card(self, parent, title, value):

        card = tk.Frame(parent, bg="white", padx=25, pady=20)
        card.pack(side="left", fill="x", expand=True, padx=8)

        tk.Label(
            card,
            text=title,
            font=("Arial", 12),
            bg="white",
            fg="gray"
        ).pack()

        label = tk.Label(
            card,
            text=value,
            font=("Arial", 23, "bold"),
            bg="white",
            fg="#2563EB"
        )
        label.pack(pady=5)

        return label

    # Add Task Window
    def add_task_window(self):

        window = tk.Toplevel(self.root)
        window.title("Add New Task")
        window.geometry("350x350")
        window.configure(bg="white")

        tk.Label(
            window,
            text="Add New Task",
            font=("Arial", 18, "bold"),
            bg="white"
        ).pack(pady=15)

        tk.Label(window, text="Task Name", bg="white").pack()

        name_entry = tk.Entry(window, width=30)
        name_entry.pack(pady=5)

        tk.Label(window, text="Priority", bg="white").pack()

        priority = ttk.Combobox(
            window,
            values=["High", "Medium", "Low"],
            state="readonly"
        )
        priority.pack(pady=5)
        priority.set("Medium")

        tk.Label(window, text="Due Date (DD-MM-YYYY)", bg="white").pack()

        date_entry = tk.Entry(window, width=30)
        date_entry.pack(pady=5)

        def save_task():

            name = name_entry.get()
            level = priority.get()
            date = date_entry.get()

            if name == "" or date == "":
                messagebox.showwarning("Warning", "Fill all fields")
                return

            self.table.insert(
                "",
                "end",
                values=(
                    self.task_id,
                    name,
                    level,
                    date,
                    "Pending"
                )
            )

            self.task_id += 1
            self.update_dashboard()
            window.destroy()

        tk.Button(
            window,
            text="Save Task",
            bg="#16A34A",
            fg="white",
            command=save_task
        ).pack(pady=20, ipadx=20, ipady=5)

    # Complete Task
    def complete_task(self):

        selected = self.table.selection()

        if not selected:
            messagebox.showwarning("Warning", "Select a task")
            return

        for item in selected:
            values = list(self.table.item(item, "values"))
            values[4] = "Completed"

            self.table.item(item, values=values)

        self.update_dashboard()

    # Delete Task
    def delete_task(self):

        selected = self.table.selection()

        if not selected:
            messagebox.showwarning("Warning", "Select a task")
            return

        for item in selected:
            self.table.delete(item)

        self.update_dashboard()

    # Search Task
    def search_task(self):

        search = self.search_entry.get().lower()

        for item in self.table.get_children():

            values = self.table.item(item, "values")

            if search in str(values[1]).lower():
                self.table.selection_set(item)
                self.table.focus(item)
                self.table.see(item)
                return

        messagebox.showinfo("Search", "Task not found")

    # Update Dashboard Cards
    def update_dashboard(self):

        tasks = [
            self.table.item(item, "values")
            for item in self.table.get_children()
        ]

        total = len(tasks)
        completed = sum(1 for task in tasks if task[4] == "Completed")
        pending = total - completed

        self.total_label.config(text=str(total))
        self.pending_label.config(text=str(pending))
        self.completed_label.config(text=str(completed))

