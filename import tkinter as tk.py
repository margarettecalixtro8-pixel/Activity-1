import tkinter as tk
from tkinter import ttk

class CoursesDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("My Courses Dashboard")
        self.root.geometry("1000x700")
        self.root.configure(bg="#f3e8ff")
        
        # Course data
        self.courses = [
            {
                "id": 1,
                "code": "3rd_BSCS 3-2 PROF C4",
                "name": "E-Commerce",
                "color": "#e9d5ff"
            },
            {
                "id": 2,
                "code": "3rd_BSCS 3-2 CS 10",
                "name": "Software Engineering 2",
                "color": "#c7d2fe"
            },
            {
                "id": 3,
                "code": "3rd_BSCS 3-2 CS ELEC 1",
                "name": "Computer Graphics",
                "color": "#ddd6fe"
            },
            {
                "id": 4,
                "code": "3rd_BSCS 3-2 STAT",
                "name": "Statistics and Probability",
                "color": "#e9d5ff"
            },
            {
                "id": 5,
                "code": "3rd_BSCS 3-2 CS ELEC 2",
                "name": "Application Development",
                "color": "#f5d0fe"
            },
            {
                "id": 6,
                "code": "3rd_BSCS 3-2 THS 1",
                "name": "Thesis Writing 1",
                "color": "#c7d2fe"
            },
            {
                "id": 7,
                "code": "3rd_BSCS 3-2 EN 3B",
                "name": "Technical Writing",
                "color": "#ddd6fe"
            }
        ]
        
        self.create_widgets()
    
    def create_widgets(self):
        # Header Frame
        header_frame = tk.Frame(self.root, bg="#f3e8ff")
        header_frame.pack(fill=tk.X, padx=20, pady=20)
        
        title_label = tk.Label(
            header_frame,
            text="My Courses",
            font=("Arial", 28, "bold"),
            bg="#f3e8ff",
            fg="#581c87"
        )
        title_label.pack(anchor=tk.W)
        
        subtitle_label = tk.Label(
            header_frame,
            text="3rd Year BSCS 3-2 • CCSIT",
            font=("Arial", 12),
            bg="#f3e8ff",
            fg="#7c3aed"
        )
        subtitle_label.pack(anchor=tk.W)
        
        # Stats Frame
        stats_frame = tk.Frame(self.root, bg="#f3e8ff")
        stats_frame.pack(fill=tk.X, padx=20, pady=(0, 20))
        
        # Total Courses Card
        total_card = tk.Frame(stats_frame, bg="white", relief=tk.RAISED, bd=1)
        total_card.pack(side=tk.LEFT, padx=(0, 10), ipadx=15, ipady=10)
        
        tk.Label(
            total_card,
            text="Total Courses",
            font=("Arial", 10),
            bg="white",
            fg="#7c3aed"
        ).pack()
        
        tk.Label(
            total_card,
            text=str(len(self.courses)),
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#581c87"
        ).pack()
        
        # Department Card
        dept_card = tk.Frame(stats_frame, bg="white", relief=tk.RAISED, bd=1)
        dept_card.pack(side=tk.LEFT, ipadx=15, ipady=10)
        
        tk.Label(
            dept_card,
            text="Department",
            font=("Arial", 10),
            bg="white",
            fg="#7c3aed"
        ).pack()
        
        tk.Label(
            dept_card,
            text="CCSIT",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#581c87"
        ).pack()
        
        # Canvas with Scrollbar for courses
        canvas_frame = tk.Frame(self.root, bg="#f3e8ff")
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        canvas = tk.Canvas(canvas_frame, bg="#f3e8ff", highlightthickness=0)
        scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#f3e8ff")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Create course cards
        for i, course in enumerate(self.courses):
            row = i // 3
            col = i % 3
            self.create_course_card(scrollable_frame, course, row, col)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def create_course_card(self, parent, course, row, col):
        card = tk.Frame(
            parent,
            bg="white",
            relief=tk.RAISED,
            bd=1,
            cursor="hand2"
        )
        card.grid(row=row, column=col, padx=10, pady=10, sticky="nsew", ipadx=15, ipady=15)
        
        # Configure grid weights
        parent.grid_columnconfigure(col, weight=1, minsize=280)
        
        # Icon placeholder with color
        icon_frame = tk.Frame(card, bg=course["color"], width=50, height=50)
        icon_frame.pack(anchor=tk.W, pady=(0, 10))
        icon_frame.pack_propagate(False)
        
        icon_label = tk.Label(
            icon_frame,
            text="📚",
            font=("Arial", 20),
            bg=course["color"]
        )
        icon_label.place(relx=0.5, rely=0.5, anchor="center")
        
        # Course name
        name_label = tk.Label(
            card,
            text=course["name"],
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#581c87",
            wraplength=250,
            justify=tk.LEFT
        )
        name_label.pack(anchor=tk.W, pady=(0, 5))
        
        # Course code
        code_label = tk.Label(
            card,
            text=course["code"],
            font=("Arial", 9),
            bg="white",
            fg="#7c3aed",
            wraplength=250,
            justify=tk.LEFT
        )
        code_label.pack(anchor=tk.W, pady=(0, 10))
        
        # CCSIT badge
        badge_frame = tk.Frame(card, bg="#e9d5ff", relief=tk.FLAT)
        badge_frame.pack(anchor=tk.W)
        
        badge_label = tk.Label(
            badge_frame,
            text="CCSIT",
            font=("Arial", 9, "bold"),
            bg="#e9d5ff",
            fg="#6b21a8",
            padx=10,
            pady=3
        )
        badge_label.pack()
        
        # Bind click event
        card.bind("<Button-1>", lambda e: self.show_course_details(course))
        for widget in card.winfo_children():
            widget.bind("<Button-1>", lambda e: self.show_course_details(course))
    
    def show_course_details(self, course):
        details_window = tk.Toplevel(self.root)
        details_window.title(f"{course['name']} - Details")
        details_window.geometry("500x300")
        details_window.configure(bg="#e9d5ff")
        
        # Header
        header_frame = tk.Frame(details_window, bg=course["color"])
        header_frame.pack(fill=tk.X, padx=20, pady=20)
        
        tk.Label(
            header_frame,
            text=course["name"],
            font=("Arial", 20, "bold"),
            bg=course["color"],
            fg="#581c87"
        ).pack(anchor=tk.W, padx=15, pady=(10, 5))
        
        tk.Label(
            header_frame,
            text=course["code"],
            font=("Arial", 11),
            bg=course["color"],
            fg="#7c3aed"
        ).pack(anchor=tk.W, padx=15, pady=(0, 10))
        
        # Details Frame
        details_frame = tk.Frame(details_window, bg="#e9d5ff")
        details_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Status
        self.create_detail_box(details_frame, "Status", "Active", 0)
        
        # Department
        self.create_detail_box(details_frame, "Department", "CCSIT", 1)
        
        # Year
        self.create_detail_box(details_frame, "Year", "3rd Year", 2)
    
    def create_detail_box(self, parent, label, value, col):
        box = tk.Frame(parent, bg="white", relief=tk.RAISED, bd=1)
        box.grid(row=0, column=col, padx=5, pady=5, sticky="nsew", ipadx=20, ipady=15)
        
        parent.grid_columnconfigure(col, weight=1)
        
        tk.Label(
            box,
            text=label,
            font=("Arial", 10),
            bg="white",
            fg="#7c3aed"
        ).pack()
        
        tk.Label(
            box,
            text=value,
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#581c87"
        ).pack()


if __name__ == "__main__":
    root = tk.Tk()
    app = CoursesDashboard(root)
    root.mainloop()