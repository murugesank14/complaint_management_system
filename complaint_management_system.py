import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import json
import os
from datetime import datetime

class ComplaintManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Complaint Management System")
        self.root.geometry("1000x700")
        self.root.configure(bg="#f0f0f0")
        
        # Data file
        self.data_file = "complaints.json"
        self.complaints = self.load_complaints()
        self.complaint_counter = self.get_next_id()
        
        # Color scheme
        self.primary_color = "#2c3e50"
        self.secondary_color = "#3498db"
        self.success_color = "#27ae60"
        self.warning_color = "#e74c3c"
        self.bg_color = "#ecf0f1"
        
        self.setup_ui()
        self.refresh_complaint_list()
    
    def load_complaints(self):
        """Load complaints from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def save_complaints(self):
        """Save complaints to JSON file"""
        with open(self.data_file, 'w') as f:
            json.dump(self.complaints, f, indent=4)
    
    def get_next_id(self):
        """Get next complaint ID"""
        if not self.complaints:
            return 1
        return max([c['id'] for c in self.complaints]) + 1
    
    def setup_ui(self):
        """Setup the user interface"""
        # Title bar
        title_frame = tk.Frame(self.root, bg=self.primary_color, height=80)
        title_frame.pack(fill="x")
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame, 
            text="🎫 Complaint Management System",
            font=("Arial", 24, "bold"),
            bg=self.primary_color,
            fg="white"
        )
        title_label.pack(pady=20)
        
        # Main container
        main_container = tk.Frame(self.root, bg=self.bg_color)
        main_container.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Left panel - Form
        left_panel = tk.Frame(main_container, bg="white", relief="raised", bd=2)
        left_panel.pack(side="left", fill="both", expand=True, padx=(0, 5))
        
        # Form title
        form_title = tk.Label(
            left_panel,
            text="Submit New Complaint",
            font=("Arial", 16, "bold"),
            bg="white",
            fg=self.primary_color
        )
        form_title.pack(pady=15)
        
        # Form fields
        form_frame = tk.Frame(left_panel, bg="white")
        form_frame.pack(padx=20, pady=10, fill="both", expand=True)
        
        # Name
        tk.Label(form_frame, text="Name:", font=("Arial", 11, "bold"), bg="white").grid(row=0, column=0, sticky="w", pady=8)
        self.name_entry = tk.Entry(form_frame, font=("Arial", 11), width=30)
        self.name_entry.grid(row=0, column=1, pady=8, padx=10)
        
        # Email
        tk.Label(form_frame, text="Email:", font=("Arial", 11, "bold"), bg="white").grid(row=1, column=0, sticky="w", pady=8)
        self.email_entry = tk.Entry(form_frame, font=("Arial", 11), width=30)
        self.email_entry.grid(row=1, column=1, pady=8, padx=10)
        
        # Phone
        tk.Label(form_frame, text="Phone:", font=("Arial", 11, "bold"), bg="white").grid(row=2, column=0, sticky="w", pady=8)
        self.phone_entry = tk.Entry(form_frame, font=("Arial", 11), width=30)
        self.phone_entry.grid(row=2, column=1, pady=8, padx=10)
        
        # Category
        tk.Label(form_frame, text="Category:", font=("Arial", 11, "bold"), bg="white").grid(row=3, column=0, sticky="w", pady=8)
        self.category_var = tk.StringVar()
        categories = ["Service Issue", "Product Defect", "Billing Problem", "Technical Support", "Other"]
        self.category_combo = ttk.Combobox(form_frame, textvariable=self.category_var, values=categories, font=("Arial", 11), width=28, state="readonly")
        self.category_combo.grid(row=3, column=1, pady=8, padx=10)
        self.category_combo.current(0)
        
        # Priority
        tk.Label(form_frame, text="Priority:", font=("Arial", 11, "bold"), bg="white").grid(row=4, column=0, sticky="w", pady=8)
        self.priority_var = tk.StringVar()
        priorities = ["Low", "Medium", "High", "Critical"]
        self.priority_combo = ttk.Combobox(form_frame, textvariable=self.priority_var, values=priorities, font=("Arial", 11), width=28, state="readonly")
        self.priority_combo.grid(row=4, column=1, pady=8, padx=10)
        self.priority_combo.current(1)
        
        # Description
        tk.Label(form_frame, text="Description:", font=("Arial", 11, "bold"), bg="white").grid(row=5, column=0, sticky="nw", pady=8)
        self.description_text = scrolledtext.ScrolledText(form_frame, font=("Arial", 10), width=30, height=8, wrap=tk.WORD)
        self.description_text.grid(row=5, column=1, pady=8, padx=10)
        
        # Buttons
        button_frame = tk.Frame(left_panel, bg="white")
        button_frame.pack(pady=15)
        
        submit_btn = tk.Button(
            button_frame,
            text="Submit Complaint",
            font=("Arial", 12, "bold"),
            bg=self.success_color,
            fg="white",
            width=15,
            cursor="hand2",
            command=self.submit_complaint
        )
        submit_btn.pack(side="left", padx=5)
        
        clear_btn = tk.Button(
            button_frame,
            text="Clear Form",
            font=("Arial", 12, "bold"),
            bg=self.warning_color,
            fg="white",
            width=15,
            cursor="hand2",
            command=self.clear_form
        )
        clear_btn.pack(side="left", padx=5)
        
        # Right panel - List
        right_panel = tk.Frame(main_container, bg="white", relief="raised", bd=2)
        right_panel.pack(side="right", fill="both", expand=True, padx=(5, 0))
        
        # List title
        list_title = tk.Label(
            right_panel,
            text="Complaint List",
            font=("Arial", 16, "bold"),
            bg="white",
            fg=self.primary_color
        )
        list_title.pack(pady=15)
        
        # Search and filter
        search_frame = tk.Frame(right_panel, bg="white")
        search_frame.pack(padx=10, pady=5, fill="x")
        
        tk.Label(search_frame, text="Filter by Status:", font=("Arial", 10), bg="white").pack(side="left", padx=5)
        self.filter_var = tk.StringVar(value="All")
        filter_combo = ttk.Combobox(search_frame, textvariable=self.filter_var, values=["All", "Pending", "In Progress", "Resolved", "Closed"], font=("Arial", 10), width=12, state="readonly")
        filter_combo.pack(side="left", padx=5)
        filter_combo.bind("<<ComboboxSelected>>", lambda e: self.refresh_complaint_list())
        
        refresh_btn = tk.Button(
            search_frame,
            text="🔄 Refresh",
            font=("Arial", 10),
            bg=self.secondary_color,
            fg="white",
            cursor="hand2",
            command=self.refresh_complaint_list
        )
        refresh_btn.pack(side="right", padx=5)
        
        # Treeview
        tree_frame = tk.Frame(right_panel, bg="white")
        tree_frame.pack(padx=10, pady=10, fill="both", expand=True)
        
        # Scrollbars
        tree_scroll_y = ttk.Scrollbar(tree_frame, orient="vertical")
        tree_scroll_x = ttk.Scrollbar(tree_frame, orient="horizontal")
        
        self.tree = ttk.Treeview(
            tree_frame,
            columns=("ID", "Name", "Category", "Priority", "Status", "Date"),
            show="headings",
            yscrollcommand=tree_scroll_y.set,
            xscrollcommand=tree_scroll_x.set
        )
        
        tree_scroll_y.config(command=self.tree.yview)
        tree_scroll_x.config(command=self.tree.xview)
        tree_scroll_y.pack(side="right", fill="y")
        tree_scroll_x.pack(side="bottom", fill="x")
        self.tree.pack(fill="both", expand=True)
        
        # Columns
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Category", text="Category")
        self.tree.heading("Priority", text="Priority")
        self.tree.heading("Status", text="Status")
        self.tree.heading("Date", text="Date")
        
        self.tree.column("ID", width=50)
        self.tree.column("Name", width=120)
        self.tree.column("Category", width=120)
        self.tree.column("Priority", width=80)
        self.tree.column("Status", width=100)
        self.tree.column("Date", width=100)
        
        # Bind selection
        self.tree.bind("<Double-1>", self.view_complaint_details)
        
        # Action buttons
        action_frame = tk.Frame(right_panel, bg="white")
        action_frame.pack(pady=10)
        
        view_btn = tk.Button(
            action_frame,
            text="View Details",
            font=("Arial", 10),
            bg=self.secondary_color,
            fg="white",
            width=12,
            cursor="hand2",
            command=self.view_complaint_details
        )
        view_btn.pack(side="left", padx=5)
        
        update_btn = tk.Button(
            action_frame,
            text="Update Status",
            font=("Arial", 10),
            bg=self.success_color,
            fg="white",
            width=12,
            cursor="hand2",
            command=self.update_status
        )
        update_btn.pack(side="left", padx=5)
        
        delete_btn = tk.Button(
            action_frame,
            text="Delete",
            font=("Arial", 10),
            bg=self.warning_color,
            fg="white",
            width=12,
            cursor="hand2",
            command=self.delete_complaint
        )
        delete_btn.pack(side="left", padx=5)
        
        # Statistics
        stats_frame = tk.Frame(right_panel, bg=self.bg_color, relief="raised", bd=1)
        stats_frame.pack(pady=10, padx=10, fill="x")
        
        self.stats_label = tk.Label(
            stats_frame,
            text="",
            font=("Arial", 10),
            bg=self.bg_color,
            fg=self.primary_color
        )
        self.stats_label.pack(pady=5)
        self.update_statistics()
    
    def submit_complaint(self):
        """Submit a new complaint"""
        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()
        phone = self.phone_entry.get().strip()
        category = self.category_var.get()
        priority = self.priority_var.get()
        description = self.description_text.get("1.0", tk.END).strip()
        
        if not name or not email or not description:
            messagebox.showerror("Error", "Please fill in all required fields (Name, Email, Description)")
            return
        
        complaint = {
            "id": self.complaint_counter,
            "name": name,
            "email": email,
            "phone": phone,
            "category": category,
            "priority": priority,
            "description": description,
            "status": "Pending",
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        self.complaints.append(complaint)
        self.save_complaints()
        self.complaint_counter += 1
        
        messagebox.showinfo("Success", f"Complaint #{complaint['id']} submitted successfully!")
        self.clear_form()
        self.refresh_complaint_list()
    
    def clear_form(self):
        """Clear all form fields"""
        self.name_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.category_combo.current(0)
        self.priority_combo.current(1)
        self.description_text.delete("1.0", tk.END)
    
    def refresh_complaint_list(self):
        """Refresh the complaint list"""
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        filter_status = self.filter_var.get()
        
        for complaint in self.complaints:
            if filter_status == "All" or complaint["status"] == filter_status:
                date_only = complaint["date"].split()[0]
                self.tree.insert("", "end", values=(
                    complaint["id"],
                    complaint["name"],
                    complaint["category"],
                    complaint["priority"],
                    complaint["status"],
                    date_only
                ))
        
        self.update_statistics()
    
    def view_complaint_details(self, event=None):
        """View detailed information of selected complaint"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a complaint to view")
            return
        
        item = self.tree.item(selected[0])
        complaint_id = item["values"][0]
        
        complaint = next((c for c in self.complaints if c["id"] == complaint_id), None)
        if not complaint:
            return
        
        # Create details window
        details_window = tk.Toplevel(self.root)
        details_window.title(f"Complaint #{complaint_id} Details")
        details_window.geometry("500x600")
        details_window.configure(bg="white")
        
        # Title
        title = tk.Label(
            details_window,
            text=f"Complaint #{complaint_id}",
            font=("Arial", 18, "bold"),
            bg=self.primary_color,
            fg="white"
        )
        title.pack(fill="x", pady=15)
        
        # Details frame
        details_frame = tk.Frame(details_window, bg="white")
        details_frame.pack(padx=20, pady=10, fill="both", expand=True)
        
        fields = [
            ("Name:", complaint["name"]),
            ("Email:", complaint["email"]),
            ("Phone:", complaint["phone"]),
            ("Category:", complaint["category"]),
            ("Priority:", complaint["priority"]),
            ("Status:", complaint["status"]),
            ("Date:", complaint["date"]),
            ("Description:", complaint["description"])
        ]
        
        for i, (label, value) in enumerate(fields):
            tk.Label(details_frame, text=label, font=("Arial", 11, "bold"), bg="white", anchor="w").grid(row=i, column=0, sticky="nw", pady=8, padx=5)
            
            if label == "Description:":
                text_widget = scrolledtext.ScrolledText(details_frame, font=("Arial", 10), height=10, wrap=tk.WORD)
                text_widget.grid(row=i, column=1, sticky="ew", pady=8, padx=5)
                text_widget.insert("1.0", value)
                text_widget.config(state="disabled")
            else:
                tk.Label(details_frame, text=value, font=("Arial", 11), bg="white", anchor="w").grid(row=i, column=1, sticky="w", pady=8, padx=5)
        
        details_frame.columnconfigure(1, weight=1)
        
        # Close button
        close_btn = tk.Button(
            details_window,
            text="Close",
            font=("Arial", 12),
            bg=self.secondary_color,
            fg="white",
            width=15,
            cursor="hand2",
            command=details_window.destroy
        )
        close_btn.pack(pady=15)
    
    def update_status(self):
        """Update complaint status"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a complaint to update")
            return
        
        item = self.tree.item(selected[0])
        complaint_id = item["values"][0]
        
        complaint = next((c for c in self.complaints if c["id"] == complaint_id), None)
        if not complaint:
            return
        
        # Create status update window
        status_window = tk.Toplevel(self.root)
        status_window.title("Update Status")
        status_window.geometry("350x200")
        status_window.configure(bg="white")
        
        tk.Label(
            status_window,
            text=f"Update Status for Complaint #{complaint_id}",
            font=("Arial", 12, "bold"),
            bg="white"
        ).pack(pady=20)
        
        tk.Label(status_window, text="Select New Status:", font=("Arial", 11), bg="white").pack(pady=10)
        
        status_var = tk.StringVar(value=complaint["status"])
        statuses = ["Pending", "In Progress", "Resolved", "Closed"]
        status_combo = ttk.Combobox(status_window, textvariable=status_var, values=statuses, font=("Arial", 11), width=20, state="readonly")
        status_combo.pack(pady=10)
        
        def save_status():
            complaint["status"] = status_var.get()
            self.save_complaints()
            self.refresh_complaint_list()
            messagebox.showinfo("Success", "Status updated successfully!")
            status_window.destroy()
        
        tk.Button(
            status_window,
            text="Update",
            font=("Arial", 11),
            bg=self.success_color,
            fg="white",
            width=15,
            cursor="hand2",
            command=save_status
        ).pack(pady=15)
    
    def delete_complaint(self):
        """Delete selected complaint"""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a complaint to delete")
            return
        
        item = self.tree.item(selected[0])
        complaint_id = item["values"][0]
        
        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete complaint #{complaint_id}?"):
            self.complaints = [c for c in self.complaints if c["id"] != complaint_id]
            self.save_complaints()
            self.refresh_complaint_list()
            messagebox.showinfo("Success", "Complaint deleted successfully!")
    
    def update_statistics(self):
        """Update statistics display"""
        total = len(self.complaints)
        pending = len([c for c in self.complaints if c["status"] == "Pending"])
        in_progress = len([c for c in self.complaints if c["status"] == "In Progress"])
        resolved = len([c for c in self.complaints if c["status"] == "Resolved"])
        closed = len([c for c in self.complaints if c["status"] == "Closed"])
        
        stats_text = f"Total: {total} | Pending: {pending} | In Progress: {in_progress} | Resolved: {resolved} | Closed: {closed}"
        self.stats_label.config(text=stats_text)

if __name__ == "__main__":
    root = tk.Tk()
    app = ComplaintManagementSystem(root)
    root.mainloop()