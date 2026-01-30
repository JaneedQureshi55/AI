import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from database import StudentDatabase

class StudentRecordSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Record System")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        # Initialize database
        self.db = StudentDatabase()
        
        # Current student ID for editing
        self.current_student_id = None
        
        # Create the GUI
        self.create_widgets()
        self.refresh_student_list()
    
    def create_widgets(self):
        """Create all GUI widgets"""
        
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(main_frame, text="Student Record System", font=("Arial", 18, "bold"))
        title_label.grid(row=0, column=0, columnspan=3, pady=10)
        
        # Left Frame - Input Form
        left_frame = ttk.LabelFrame(main_frame, text="Student Information", padding="10")
        left_frame.grid(row=1, column=0, rowspan=2, padx=5, pady=5, sticky=(tk.N, tk.S))
        
        # Form fields
        fields = [
            ("Roll No:", "roll_no"),
            ("Name:", "name"),
            ("Email:", "email"),
            ("Phone:", "phone"),
            ("Address:", "address"),
            ("Date of Birth (YYYY-MM-DD):", "dob"),
            ("Grade:", "grade"),
            ("GPA:", "gpa"),
            ("Enrollment Date (YYYY-MM-DD):", "enrollment_date")
        ]
        
        self.entries = {}
        
        for i, (label, key) in enumerate(fields):
            ttk.Label(left_frame, text=label).grid(row=i, column=0, sticky=tk.W, pady=5)
            
            if key == "address":
                # Multi-line text for address
                entry = tk.Text(left_frame, width=30, height=3)
            else:
                entry = ttk.Entry(left_frame, width=30)
            
            entry.grid(row=i, column=1, pady=5, padx=5)
            self.entries[key] = entry
        
        # Buttons for form
        button_frame = ttk.Frame(left_frame)
        button_frame.grid(row=len(fields), column=0, columnspan=2, pady=10)
        
        ttk.Button(button_frame, text="Add Student", command=self.add_student).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Update Student", command=self.update_student).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Clear", command=self.clear_form).pack(side=tk.LEFT, padx=5)
        
        # Right Frame - Student List
        right_frame = ttk.LabelFrame(main_frame, text="Student Records", padding="10")
        right_frame.grid(row=1, column=1, columnspan=2, padx=5, pady=5, sticky=(tk.N, tk.S, tk.E, tk.W))
        
        # Search frame
        search_frame = ttk.Frame(right_frame)
        search_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(search_frame, text="Search:").pack(side=tk.LEFT, padx=5)
        self.search_var = tk.StringVar()
        self.search_var.trace('w', lambda *args: self.search_students())
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=30)
        search_entry.pack(side=tk.LEFT, padx=5)
        
        # Treeview for displaying students
        tree_frame = ttk.Frame(right_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Treeview
        self.tree = ttk.Treeview(tree_frame, columns=("ID", "Roll No", "Name", "Email", "Phone", "Grade", "GPA"), 
                                 height=20, yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.tree.yview)
        
        self.tree.column("#0", width=0, stretch=tk.NO)
        self.tree.column("ID", anchor=tk.CENTER, width=30)
        self.tree.column("Roll No", anchor=tk.CENTER, width=70)
        self.tree.column("Name", anchor=tk.W, width=120)
        self.tree.column("Email", anchor=tk.W, width=130)
        self.tree.column("Phone", anchor=tk.CENTER, width=100)
        self.tree.column("Grade", anchor=tk.CENTER, width=60)
        self.tree.column("GPA", anchor=tk.CENTER, width=50)
        
        self.tree.heading("#0", text="", anchor=tk.W)
        self.tree.heading("ID", text="ID", anchor=tk.CENTER)
        self.tree.heading("Roll No", text="Roll No", anchor=tk.CENTER)
        self.tree.heading("Name", text="Name", anchor=tk.W)
        self.tree.heading("Email", text="Email", anchor=tk.W)
        self.tree.heading("Phone", text="Phone", anchor=tk.CENTER)
        self.tree.heading("Grade", text="Grade", anchor=tk.CENTER)
        self.tree.heading("GPA", text="GPA", anchor=tk.CENTER)
        
        self.tree.pack(fill=tk.BOTH, expand=True)
        self.tree.bind('<<TreeviewSelect>>', self.on_treeview_select)
        
        # Control buttons frame
        control_frame = ttk.Frame(right_frame)
        control_frame.pack(fill=tk.X, pady=5)
        
        ttk.Button(control_frame, text="View Details", command=self.view_details).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Delete Selected", command=self.delete_student).pack(side=tk.LEFT, padx=5)
        ttk.Button(control_frame, text="Refresh", command=self.refresh_student_list).pack(side=tk.LEFT, padx=5)
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        right_frame.columnconfigure(0, weight=1)
        right_frame.rowconfigure(1, weight=1)
    
    def add_student(self):
        """Add a new student"""
        if not self.validate_form():
            return
        
        roll_no = self.entries["roll_no"].get()
        name = self.entries["name"].get()
        email = self.entries["email"].get()
        phone = self.entries["phone"].get()
        address = self.entries["address"].get("1.0", tk.END)
        dob = self.entries["dob"].get()
        grade = self.entries["grade"].get()
        gpa = self.entries["gpa"].get()
        enrollment_date = self.entries["enrollment_date"].get()
        
        success, message = self.db.add_student(roll_no, name, email, phone, address, dob, grade, gpa, enrollment_date)
        
        if success:
            messagebox.showinfo("Success", message)
            self.clear_form()
            self.refresh_student_list()
        else:
            messagebox.showerror("Error", message)
    
    def update_student(self):
        """Update the selected student"""
        if self.current_student_id is None:
            messagebox.showwarning("Warning", "Please select a student to update!")
            return
        
        if not self.validate_form():
            return
        
        roll_no = self.entries["roll_no"].get()
        name = self.entries["name"].get()
        email = self.entries["email"].get()
        phone = self.entries["phone"].get()
        address = self.entries["address"].get("1.0", tk.END)
        dob = self.entries["dob"].get()
        grade = self.entries["grade"].get()
        gpa = self.entries["gpa"].get()
        enrollment_date = self.entries["enrollment_date"].get()
        
        success, message = self.db.update_student(
            self.current_student_id, roll_no, name, email, phone, address, dob, grade, gpa, enrollment_date
        )
        
        if success:
            messagebox.showinfo("Success", message)
            self.clear_form()
            self.refresh_student_list()
        else:
            messagebox.showerror("Error", message)
    
    def delete_student(self):
        """Delete the selected student"""
        selection = self.tree.selection()
        
        if not selection:
            messagebox.showwarning("Warning", "Please select a student to delete!")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this student?"):
            item = self.tree.item(selection[0])
            student_id = item["values"][0]
            
            success, message = self.db.delete_student(student_id)
            
            if success:
                messagebox.showinfo("Success", message)
                self.clear_form()
                self.refresh_student_list()
            else:
                messagebox.showerror("Error", message)
    
    def on_treeview_select(self, event):
        """Load student details when selected"""
        selection = self.tree.selection()
        
        if selection:
            item = self.tree.item(selection[0])
            student_id = item["values"][0]
            
            student = self.db.get_student_by_id(student_id)
            
            if student:
                self.current_student_id = student_id
                self.populate_form(student)
    
    def populate_form(self, student):
        """Populate the form with student data"""
        self.entries["roll_no"].delete(0, tk.END)
        self.entries["roll_no"].insert(0, student[1])
        
        self.entries["name"].delete(0, tk.END)
        self.entries["name"].insert(0, student[2])
        
        self.entries["email"].delete(0, tk.END)
        self.entries["email"].insert(0, student[3] or "")
        
        self.entries["phone"].delete(0, tk.END)
        self.entries["phone"].insert(0, student[4] or "")
        
        self.entries["address"].delete("1.0", tk.END)
        self.entries["address"].insert("1.0", student[5] or "")
        
        self.entries["dob"].delete(0, tk.END)
        self.entries["dob"].insert(0, student[6] or "")
        
        self.entries["grade"].delete(0, tk.END)
        self.entries["grade"].insert(0, student[7] or "")
        
        self.entries["gpa"].delete(0, tk.END)
        self.entries["gpa"].insert(0, str(student[8]) if student[8] else "")
        
        self.entries["enrollment_date"].delete(0, tk.END)
        self.entries["enrollment_date"].insert(0, student[9] or "")
    
    def clear_form(self):
        """Clear all form fields"""
        for entry in self.entries.values():
            if isinstance(entry, tk.Text):
                entry.delete("1.0", tk.END)
            else:
                entry.delete(0, tk.END)
        self.current_student_id = None
    
    def refresh_student_list(self):
        """Refresh the student list in treeview"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Add students
        students = self.db.get_all_students()
        for student in students:
            self.tree.insert("", "end", values=(
                student[0],  # ID
                student[1],  # Roll No
                student[2],  # Name
                student[3],  # Email
                student[4],  # Phone
                student[7],  # Grade
                student[8]   # GPA
            ))
    
    def search_students(self):
        """Search students based on search query"""
        query = self.search_var.get()
        
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        if query:
            students = self.db.search_student(query)
        else:
            students = self.db.get_all_students()
        
        # Add students
        for student in students:
            self.tree.insert("", "end", values=(
                student[0],  # ID
                student[1],  # Roll No
                student[2],  # Name
                student[3],  # Email
                student[4],  # Phone
                student[7],  # Grade
                student[8]   # GPA
            ))
    
    def view_details(self):
        """View detailed information of selected student"""
        selection = self.tree.selection()
        
        if not selection:
            messagebox.showwarning("Warning", "Please select a student!")
            return
        
        item = self.tree.item(selection[0])
        student_id = item["values"][0]
        
        student = self.db.get_student_by_id(student_id)
        
        if student:
            details = f"""
Student ID: {student[0]}
Roll Number: {student[1]}
Name: {student[2]}
Email: {student[3]}
Phone: {student[4]}
Address: {student[5]}
Date of Birth: {student[6]}
Grade: {student[7]}
GPA: {student[8]}
Enrollment Date: {student[9]}
            """
            messagebox.showinfo("Student Details", details)
    
    def validate_form(self):
        """Validate form input"""
        roll_no = self.entries["roll_no"].get().strip()
        name = self.entries["name"].get().strip()
        
        if not roll_no or not name:
            messagebox.showerror("Error", "Roll Number and Name are required!")
            return False
        
        try:
            gpa = self.entries["gpa"].get().strip()
            if gpa:
                float(gpa)
        except ValueError:
            messagebox.showerror("Error", "GPA must be a number!")
            return False
        
        return True


def main():
    root = tk.Tk()
    app = StudentRecordSystem(root)
    root.mainloop()


if __name__ == "__main__":
    main()
