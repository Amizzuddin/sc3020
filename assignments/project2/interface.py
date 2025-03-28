import os
import tkinter as tk
from tkinter import *
from tkinter import font, messagebox
import ttkbootstrap as ttk
from pipesyntax import *
from preprocessing import *
from PIL import ImageTk, Image
from ttkbootstrap.tableview import Tableview
import re

# Example Queries
QUERIES_TEXT = {
            "Query 1": "SELECT * FROM customer WHERE c_nationkey = 5", 

            "Query 2": """SELECT c_mktsegment, COUNT(*) AS total_customers 
            FROM customer 
            GROUP BY c_mktsegment""",

            "Query 3": """SELECT * FROM customer C
            WHERE EXISTS (
                SELECT 1 FROM orders O WHERE C.c_custkey = O.o_custkey
            ) AND C.c_acctbal > 5000""",

            "Query 4": """SELECT C.c_custkey, SUM(L.l_extendedprice * (1 - L.l_discount)) AS total_revenue
            FROM customer C
            JOIN orders O ON C.c_custkey = O.o_custkey
            JOIN lineitem L ON O.o_orderkey = L.l_orderkey
            WHERE O.o_orderdate = '1995-03-15'
            GROUP BY C.c_custkey
            ORDER BY total_revenue DESC""",

            "Query 5": """SELECT C.c_custkey, SUM(L.l_extendedprice * (1 - L.l_discount)) AS total_spent
            FROM customer C
            JOIN orders O ON C.c_custkey = O.o_custkey
            JOIN lineitem L ON O.o_orderkey = L.l_orderkey
            GROUP BY C.c_custkey
            ORDER BY total_spent DESC
            LIMIT 10""",

            "Query 6": """SELECT L.l_partkey, COUNT(*) AS order_count
            FROM lineitem L
            GROUP BY L.l_partkey
            ORDER BY order_count DESC
            LIMIT 5""",

            "Query 7": """SELECT C.c_mktsegment, AVG(L.l_discount) AS avg_discount
            FROM customer C
            JOIN orders O ON C.c_custkey = O.o_custkey
            JOIN lineitem L ON O.o_orderkey = L.l_orderkey
            GROUP BY C.c_mktsegment""",

            "Query 8": """SELECT C.c_custkey, COUNT(O.o_orderkey) AS num_orders
            FROM customer C
            JOIN orders O ON C.c_custkey = O.o_custkey
            GROUP BY C.c_custkey
            ORDER BY num_orders DESC
            LIMIT 10""",


            "Query 9": """SELECT 
                C.c_custkey, 
                C.c_name, 
                SUM(L.l_extendedprice * (1 - L.l_discount)) AS total_spent
            FROM customer C
            JOIN orders O ON C.c_custkey = O.o_custkey
            JOIN lineitem L ON O.o_orderkey = L.l_orderkey
            WHERE O.o_orderdate BETWEEN '1995-01-01' AND '1995-12-31'
            GROUP BY C.c_custkey, C.c_name
            HAVING SUM(L.l_extendedprice * (1 - L.l_discount)) > 10000
            ORDER BY total_spent DESC
            LIMIT 50""",

            "Query 10": """WITH CustomerRevenue AS (
                SELECT 
                    C.c_custkey, 
                    C.c_name,
                    SUM(L.l_extendedprice * (1 - L.l_discount)) AS total_spent
                FROM customer C
                JOIN orders O ON C.c_custkey = O.o_custkey
                JOIN lineitem L ON O.o_orderkey = L.l_orderkey
                GROUP BY C.c_custkey, C.c_name
            ),  
            RankedCustomers AS (
                SELECT 
                    c_custkey,
                    c_name,
                    total_spent,
                    RANK() OVER (ORDER BY total_spent DESC) AS spending_rank
                FROM CustomerRevenue
            )
            SELECT 
                RC1.c_custkey AS cust1_id, 
                RC1.c_name AS cust1_name, 
                RC1.total_spent AS cust1_spending,
                RC2.c_custkey AS cust2_id, 
                RC2.c_name AS cust2_name, 
                RC2.total_spent AS cust2_spending
            FROM RankedCustomers RC1
            JOIN RankedCustomers RC2 
                ON RC1.spending_rank + 1 = RC2.spending_rank
            ORDER BY RC1.spending_rank
            LIMIT 50""",  
        }

# Fonts
FONT_TITLE = ("Pacifico", 40)
FONT_NORMAL = ("Caveat", 18)
FONT_BOLD = ("Permanent Marker", 20)
FONT_UNDERLINE = ("Caveat", 18)

Col1 = "#3e3e3e" #darkerGrey
Col2 = "lightgray"
Col3 = "blue"

class Application(ttk.Window):
    def __init__(self, master=None):
        super().__init__(self)

        self.geometry("1920x1080")
        self.UI()

    def UI(self):
        s = ttk.Style()
        s.configure('TFrame', background=Col1)
        s.configure('QueryButton.TButton', background=Col2, foreground=Col1)  # Customize button style
        s.map('QueryButton.TButton',background=[('active', Col3)])  # Change color on hover
        self.window_container = ttk.Frame(self, style='TFrame')
        self.window_container.pack(fill=tk.BOTH)
        self.app_label = ttk.Label(self.window_container, text="SC3020 DATABASE SYSTEM PRINCIPLES: PROJECT 2", font=FONT_TITLE, anchor=CENTER, background=Col1, foreground=Col2)
        self.app_label.pack(fill=tk.X, pady=[30, 30])

        # Create Panedwindow
        panedwindow = PanedWindow(self, orient=HORIZONTAL, bd=4, bg=Col1)
        panedwindow.pack(fill=BOTH, expand=True)

        # Frame for left
        self.window_container_left = ttk.Frame(panedwindow, width=250, height=400)
        self.window_container_left.pack(fill=tk.BOTH, side=LEFT)

        # Frame for right
        self.window_container_right = ttk.Frame(panedwindow, width=250, height=400)
        self.window_container_right.pack(fill=tk.BOTH, side=RIGHT)

        panedwindow.add(self.window_container_left)
        panedwindow.add(self.window_container_right)

        #Left window
        self.sql_container1 = ttk.Frame(self.window_container_left, borderwidth=0)
        self.sql_container1.pack(pady=10, fill=tk.BOTH)

        my_label = Label(self.sql_container1, text="Example Query:", font=FONT_NORMAL)
        my_label.configure(background=Col1, foreground=Col2)
        my_label.pack(padx=10, pady=10, anchor=tk.NW)

        #Left window: Query Selector buttons
        queries = list(QUERIES_TEXT.items())
        num_columns = 5
        num_rows = (len(queries) + num_columns - 1)

        query_button_frame = ttk.Frame(self.sql_container1)
        query_button_frame.pack(padx=10, pady=10, fill=tk.X)

        value1 = tk.StringVar()
        value1.set(list(QUERIES_TEXT.keys())[0])

        for row in range(num_rows):
            for col in range(num_columns):
                index = row * num_columns + col
                if index < len(queries):
                    query_name, query_text = queries[index]
                    button = ttk.Button(query_button_frame, text=query_name, command=lambda name=query_name: update_query1_from_button(name), style='QueryButton.TButton')
                    button.grid(row=row, column=col, padx=5, pady=5, sticky="ew")

        def update_query1_from_button(query_name):
            value1.set(query_name)
            update_query1()

        def update_query1(*args):
            selected_query = value1.get()
            selected_text = QUERIES_TEXT[selected_query]
            self.query_1.delete('1.0', tk.END)
            self.query_1.insert(tk.END, selected_text)

        #Left window: Initial Query
        self.text_container1 = ttk.Frame(self.window_container_left, borderwidth=0)
        self.text_container1.pack(fill=X)

        query_label = tk.Label(self.text_container1, text="SQL Query:", font=FONT_NORMAL)
        query_label.configure(background=Col1, foreground=Col2)
        query_label.pack(padx=10, pady=(10, 0), anchor=tk.NW) 

        self.query_1 = Text(self.text_container1, width=70,height=14, wrap="word")
        self.query_1.pack(pady=10, padx=10,fill=X)

        self.submit_button = ttk.Button(self.text_container1, text="Submit", command=self.submit_queries, style='QueryButton.TButton') 
        self.submit_button.pack(pady=5, padx=10, anchor=tk.SE)

        #Left window: Pipe syntax Query
        self.text_container2 = ttk.Frame(self.window_container_left, borderwidth=0)
        self.text_container2.pack(fill=tk.X)

        result_label = tk.Label(self.text_container2, text="Pipe syntax Query:", font=FONT_NORMAL)
        result_label.configure(background=Col1, foreground=Col2)
        result_label.pack(padx=10, pady=(10, 0), anchor=tk.NW)

        self.result_text = Text(self.text_container2, width=70, height=14, wrap="word")
        self.result_text.pack(pady=10, padx=10, fill=tk.X)

        #Right window: Query Plan
        s.configure("Custom.TNotebook", tabposition="n", background=Col1, bordercolor=Col1)
        s.configure("Custom.TNotebook.Tab", background="#6C788B", foreground=Col2)
        s.map("Custom.TNotebook.Tab", background=[("selected", Col1)], foreground=[("selected", Col2)])

        self.query_container = ttk.Frame(self.window_container_right, borderwidth=0)
        self.query_container.pack(fill=tk.BOTH, padx=40, pady=20)

        self.initial_subframe = ttk.Frame(self.query_container, borderwidth=0)

        self.initial_query_plan_text = tk.Text(self.initial_subframe, width=40, height=50, wrap="word")
        self.initial_query_plan_text.pack(padx=10, pady=10, expand=True, fill=tk.BOTH)

        self.initial_subframe.pack(expand=True, fill=tk.BOTH, side=tk.LEFT)

        #Login 
        self.login_window = Toplevel(self.window_container)
        self.login_window.title("Login")
        self.login_window.grab_set()

        self.login_window.attributes('-topmost', 1)
    
        width, height = 300, 240
        x, y = (self.window_container.winfo_screenwidth() - width) // 2, (self.window_container.winfo_screenheight() - height) // 2
        self.login_window.geometry(f"{width}x{height}+{x}+{y}")
    
        labels = ["Host", "Port", "Database", "User", "Password"]
        defaults = ["localhost", "5432", "", "", ""]
        #defaults = ["localhost", "5432", "TPC-H", "postgres", ""]
        self.entries = []
    
        for i, (label, default) in enumerate(zip(labels, defaults)):
            ttk.Label(self.login_window, text=label + ":").grid(row=i, column=0, padx=5, pady=5, sticky=W)
            entry = ttk.Entry(self.login_window, show="*" if label == "Password" else None)
            entry.insert(0, default)
            entry.grid(row=i, column=1, padx=5, pady=5, sticky=W)
            self.entries.append(entry)
    
        ttk.Button(self.login_window, text="Login", command=self.login).grid(row=len(labels), column=0, columnspan=2, padx=5, pady=5)
        self.entries[0].focus_set()
        self.login_window.bind("<Return>", self.login)
        self.login_window.protocol("WM_DELETE_WINDOW", self.destroy)

        #self.login()

    def login(self, event=None):
        self.configList = [entry.get() for entry in self.entries]
        try:
            preprocessor = Preprocessing(self.configList)
            messagebox.showinfo("Login", "You are now logged in!", parent=self.login_window)
            self.login_window.destroy()
        except Exception:
            messagebox.showinfo("Failed", "Login failed", parent=self.login_window)

    def submit_queries(self):
        self.submit_button.configure(state=DISABLED)

        self.initial_query = self.query_1.get('1.0', 'end-1c').strip().replace('\n', ' ')

        preprocessor = Preprocessing(self.configList)
        query_plan = preprocessor.get_query_plan(self.initial_query)

        pipe_formatter = PipeSyntaxFormatter(query_plan)
        formatted_plan = pipe_formatter.format_query_plan_pipe_syntax(self.initial_query)

        self.result_text.delete(1.0, tk.END)

        color_mapping = {
            "red": ["Seq Scan", "Index Scan", "Bitmap Heap Scan", "FROM", "TABLE", "VALUES", "CTE", "WITH", "UNION", "UNION ALL", "INTERSECT", "EXCEPT"],
            "blue": ["Aggregate", "GROUP BY", "HAVING", "DISTINCT", "COUNT", "SUM", "AVG", "MIN", "MAX"],
            "green": ["Sort", "ORDER BY", "LIMIT", "OFFSET"],
            "purple": ["Hash Join", "Merge Join", "Nested Loop", "JOIN", "INNER JOIN", "LEFT JOIN", "RIGHT JOIN", "FULL OUTER JOIN", "CROSS JOIN", "WHERE", "AND", "OR", "EXISTS", "ANY", "ALL", "IN", "NOT IN", "LIKE", "ILIKE", "SIMILAR TO"],
            "orange": ["Gather Merge", "Parallel Processing", "Gather", "Parallel Seq Scan", "Parallel Index Scan"]
            #"cyan": ["SELECT", "AS", "CASE", "WHEN", "THEN", "ELSE", "END", "NULL", "IS NULL", "IS NOT NULL", "COALESCE", "NULLIF", "CAST", "CONVERT", "EXTRACT"]
        }

        # Apply color formatting to result_text
        for color, keywords in color_mapping.items():
            self.result_text.tag_configure(color, foreground=color)
            self.query_1.tag_configure(color, foreground=color)

        last_index = 0  # Start from the beginning of the text
        pattern = r"(" + "|".join(map(re.escape, sum(color_mapping.values(), []))) + r")"
        
        for match in re.finditer(pattern, formatted_plan):
            start, end = match.start(), match.end()
            keyword = match.group()
            self.result_text.insert(tk.END, formatted_plan[last_index:start])
            
            # Find the appropriate color
            for color, keywords in color_mapping.items():
                if keyword in keywords:
                    self.result_text.insert(tk.END, formatted_plan[start:end], color)
                    break
            
            last_index = end
        
        self.result_text.insert(tk.END, formatted_plan[last_index:])

        query_text = self.query_1.get('1.0', 'end-1c')
        self.query_1.delete(1.0, tk.END)
        
        last_index = 0  # Reset index for query text
        for match in re.finditer(pattern, query_text):
            start, end = match.start(), match.end()
            keyword = match.group()
            self.query_1.insert(tk.END, query_text[last_index:start])
            
            for color, keywords in color_mapping.items():
                if keyword in keywords:
                    self.query_1.insert(tk.END, query_text[start:end], color)
                    break
            
            last_index = end
        
        self.query_1.insert(tk.END, query_text[last_index:])

        # Build the pipe graph
        self.build_pipe(self.initial_query)
        self.submit_button.config(state="normal")

    def build_pipe(self, initial):
        preprocessor = Preprocessing(self.configList)
        title_font = FONT_TITLE
        body_font = FONT_NORMAL

        try:
            initialPlan = preprocessor.get_query_plan(self.initial_query)
        except Exception as e:
            messagebox.showerror("Error", "Please input a working SQL Query!")
            return

        try:
            # Ensure the 'img' directory exists
            if not os.path.exists("img"):
                os.makedirs("img")

            # Define paths for initial graph
            initial_graph_path = "img/initialPlan"
            initial_image_path = "img/initialPlan.png"
            
            # Generate only the initial graph (your GraphGenerator doesn't create two files)
            graph_generator = GraphGenerator(initialPlan)
            graph_generator.generate_graph(initial_graph_path)
            
            # Check if file was created successfully
            if not os.path.exists(initial_image_path):
                raise FileNotFoundError(f"File {initial_image_path} was not created by the graph generator")
                
            # Display initial graph
            self.initial_query_plan_text.config(state="normal")
            self.initial_query_plan_text.delete('1.0', END)

            imgInitial = Image.open(initial_image_path)
            w, h = imgInitial.size
            
            # Calculate appropriate scaling for the image
            # Get the actual width/height of the text widget
            self.initial_query_plan_text.update_idletasks()  # Ensure dimensions are updated
            widget_width = self.initial_query_plan_text.winfo_width()
            widget_height = self.initial_query_plan_text.winfo_height()
            
            # Avoid division by zero
            if w > 0 and h > 0 and widget_width > 0 and widget_height > 0:
                ratio = min(widget_width / w, widget_height / h)
                new_size = (int(w * ratio), int(h * ratio))
                imgInitial = imgInitial.resize(new_size)
            
            self.initial_img = ImageTk.PhotoImage(imgInitial)
            self.initial_query_plan_text.image_create(END, image=self.initial_img)
            self.initial_query_plan_text.config(state=DISABLED)

        except FileNotFoundError as e:
            messagebox.showerror("Error", f"File not found: {str(e)}")
        except Exception as e:
            import traceback
            traceback.print_exc()  # This will print the full stack trace for debugging
            messagebox.showerror("Error", f"An error occurred: {str(e)}")