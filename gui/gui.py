# GenAI Acknowledgement:
# I acknowledge the use of OpenAI ChatGPT (https://chatgpt.com/) as a GenAI-assisted reviewer.
# It provided feedback on potential improvements.
# I reviewed the suggestion, checked the code, and tested it myself.

import tkinter as tk
from tkinter import ttk, messagebox
from core.products import (read_products_from_csv, add_product, view_products, search_product, update_product, delete_product)
from core.customers import read_customers_from_csv, search_customer, add_customer, update_customer, delete_customer
from core.orders import (read_orders_from_csv, create_order, update_order_status, cancel_order)
from core.sales import daily_sales_summary, monthly_sales_summary

products = read_products_from_csv("data/products.csv")
customers = read_customers_from_csv("data/customers.csv")
orders = read_orders_from_csv("data/orders.csv")
total_sales = sum(float(order['total']) for order in orders if order['status'] == 'Completed')

root = tk.Tk()
root.title("Small Business Order Management System")
root.geometry("850x550")


# Sage Green Colour Theme
style = ttk.Style(root)
style.theme_use("clam")

root.configure(bg="#F1F5ED")

style.configure("TFrame", background="#F1F5ED")
style.configure("Sidebar.TFrame", background="#DCE8D5")

# Dashboard Styling
style.configure(
    "DashboardTitle.TLabel",
    background="#F1F5ED",
    foreground="#354333",
    font=("Helvetica", 22, "bold")
)

style.configure(
    "Welcome.TLabel",
    background="#DCE8D5",
    foreground="#354333",
    font=("Helvetica", 11),
    padding=12
)

style.configure(
    "Card.TFrame",
    background="#FFFFFF",
    relief="flat"
)

style.configure(
    "CardTitle.TLabel",
    background="#FFFFFF",
    foreground="#718B65",
    font=("Helvetica", 12, "bold")
)

style.configure(
    "CardValue.TLabel",
    background="#FFFFFF",
    foreground="#354333",
    font=("Helvetica", 24, "bold")
)

style.configure(
    "TLabel",
    background="#F1F5ED",
    foreground="#354333",
    font=("Helvetica", 10)
)

style.configure(
    "TButton",
    background="#718B65",
    foreground="#FFFFFF",
    padding=6,
    font=("Helvetica", 10, "bold")
)

style.map(
    "TButton",
    background=[("active", "#5D7553")],
    foreground=[("active", "#FFFFFF")]
)

style.configure(
    "TEntry",
    fieldbackground="#FFFFFF",
    foreground="#354333"
)

style.configure(
    "Treeview",
    background="#FFFFFF",
    foreground="#354333",
    fieldbackground="#FFFFFF",
    rowheight=25
)

style.configure(
    "Treeview.Heading",
    background="#DCE8D5",
    foreground="#354333",
    font=("Helvetica", 10, "bold")
)

style.map(
    "Treeview",
    background=[("selected", "#DCE8D5")],
    foreground=[("selected", "#354333")]
)


main_frame = ttk.Frame(root, padding="10")
main_frame.pack(fill="both", expand=True)

sidebar_frame = ttk.Frame(main_frame, width=200, padding="10", style="Sidebar.TFrame")
sidebar_frame.pack(side="left", fill="y")
sidebar_frame.pack_propagate(False)

app_title = ttk.Label(sidebar_frame, text="ORDER SYSTEM", font=("Helvetica", 14, "bold"),foreground="#354333", background="#DCE8D5")
app_title.pack(pady=10)

content_frame = ttk.Frame(main_frame, padding="10")
content_frame.pack(side="right", fill="both", expand=True)


def clear_content():
    for widget in content_frame.winfo_children():
        widget.destroy()


def show_dashboard():
    clear_content()

    products = read_products_from_csv("data/products.csv")
    customers = read_customers_from_csv("data/customers.csv")
    orders = read_orders_from_csv("data/orders.csv")
    total_sales = sum(float(order['total']) for order in orders if order['status'] == 'Completed')
    
    dashboard_label = ttk.Label(content_frame, text="Dashboard", style="DashboardTitle.TLabel")
    dashboard_label.pack(anchor="w", pady=5)

    welcome_label = ttk.Label(content_frame, text="Welcome to your Order Management System", style="Welcome.TLabel")
    welcome_label.pack(fill="x", pady=10)

    cards_frame = ttk.Frame(content_frame)
    cards_frame.columnconfigure(0, weight=1)
    cards_frame.columnconfigure(1, weight=1)
    cards_frame.pack(fill="both", expand=True, pady=10)
    card_frame = ttk.Frame(cards_frame, padding=15, style="Card.TFrame")
    card_frame.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

    products_label = ttk.Label(card_frame, text="Products", style="CardTitle.TLabel")
    products_label.pack(anchor="w", pady=5)
    products_count = ttk.Label(card_frame, text="0", style="CardValue.TLabel")
    products_count.pack(anchor="w", pady=5)
    products_count.config(text=str(len(products)))

    customer_card = ttk.Frame(cards_frame, padding=15, style="Card.TFrame")
    customers_label = ttk.Label(customer_card, text="Total Customers", style="CardTitle.TLabel")
    customers_label.pack(anchor="w", pady=5)
    customers_count = ttk.Label(customer_card, text="0", style="CardValue.TLabel")
    customers_count.pack(anchor="w", pady=5)
    customers_count.config(text=str(len(customers)))
    customer_card.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

    orders_card = ttk.Frame(cards_frame, padding=15, style="Card.TFrame")
    orders_label = ttk.Label(orders_card, text="Total Orders", style="CardTitle.TLabel")
    orders_label.pack(anchor="w", pady=5)
    orders_count = ttk.Label(orders_card, text="0", style="CardValue.TLabel")
    orders_count.pack(anchor="w", pady=5)
    orders_count.config(text=str(len(orders)))
    orders_card.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

    total_sales_card = ttk.Frame(cards_frame, padding=15, style="Card.TFrame")
    total_sales_label = ttk.Label(total_sales_card, text="Total Sales", style="CardTitle.TLabel")
    total_sales_label.pack(anchor="w", pady=5)
    total_sales_count = ttk.Label(total_sales_card, text="£0.00", style="CardValue.TLabel")
    total_sales_count.pack(anchor="w", pady=5)
    total_sales_count.config(text=f"£{total_sales:.2f}")
    total_sales_card.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")


def show_products():
    clear_content()
    products = read_products_from_csv("data/products.csv")
    products_label = ttk.Label(content_frame, text="Products", font=("Helvetica", 20, "bold"))
    products_label.pack(anchor="w", pady=5)

    search_frame = ttk.Frame(content_frame)
    search_frame.pack(anchor="w", pady=5)

    search_entry = ttk.Entry(search_frame)
    search_entry.pack(side="left", padx=5)

    search_button = ttk.Button(search_frame, text="Search")
    search_button.pack(side="left", padx=5)
    
    products_table = ttk.Treeview(
        content_frame,
        columns=("ID", "Name", "Price", "Quantity"),
        show="headings"
    )
    products_table.heading("ID", text="Product ID")
    products_table.heading("Name", text="Product Name")
    products_table.heading("Price", text="Price (£)")
    products_table.heading("Quantity", text="Stock Quantity")
    products_table.column("ID", width=100)
    products_table.column("Name", width=180)
    products_table.column("Price", width=100)
    products_table.column("Quantity", width=150)
    products_table.pack(fill="both", expand=True, pady=10)

    def search_products():
        search_term = search_entry.get()
        matching_products = search_product("data/products.csv", search_term)
        products_table.delete(*products_table.get_children())

        for product in matching_products:
            products_table.insert(
                "",
                "end",
                values=(
                    product["product_id"],
                    product["product_name"],
                    product["price"],
                    product["quantity"]
                )
            )
    search_button.config(command=search_products)
    def show_all_products():
        products_table.delete(*products_table.get_children())
        products = read_products_from_csv("data/products.csv")
        for product in products:
            products_table.insert(
                "",
                "end",
                values=(
                    product["product_id"],
                    product["product_name"],
                    product["price"],
                    product["quantity"]
                )
            )

    buttons_frame = ttk.Frame(content_frame)
    buttons_frame.pack(anchor="w", pady=5)

    show_all_button = ttk.Button(buttons_frame, text="Show All Products", command=show_all_products)
    show_all_button.pack(side="left", padx=5)

    add_product_button = ttk.Button(buttons_frame, text="Add Product", command=open_add_product_window)
    add_product_button.pack(side="left", padx=5)

    update_product_button = ttk.Button(buttons_frame, text="Update Product", command=open_update_product_window)
    update_product_button.pack(side="left", padx=5)

    delete_product_button = ttk.Button(buttons_frame, text="Delete Product", command=open_delete_product_window)
    delete_product_button.pack(side="left", padx=5)

    for product in products:
        products_table.insert(
            "",
            "end",
            values=(
                product["product_id"],
                product["product_name"],
                product["price"],
                product["quantity"]
            )
        )


def open_update_product_window():
    update_window = tk.Toplevel(root)
    update_window.title("Update Product")
    update_window.geometry("400x400")

    product_id_label = ttk.Label(update_window, text="Product ID:")
    product_id_label.pack(pady=5)
    product_id_entry = ttk.Entry(update_window)
    product_id_entry.pack(pady=5)

    product_name_label = ttk.Label(update_window, text="New Product Name:")
    product_name_label.pack(pady=5)
    product_name_entry = ttk.Entry(update_window)
    product_name_entry.pack(pady=5)

    price_label = ttk.Label(update_window, text="New Price:")
    price_label.pack(pady=5)
    price_entry = ttk.Entry(update_window)
    price_entry.pack(pady=5)

    quantity_label = ttk.Label(update_window, text="New Quantity:")
    quantity_label.pack(pady=5)
    quantity_entry = ttk.Entry(update_window)
    quantity_entry.pack(pady=5)

    def save_updated_product():
        product_id = product_id_entry.get()
        new_name = product_name_entry.get()
        new_price = price_entry.get()
        new_quantity = quantity_entry.get()

        if new_name == "":
            new_name = None

        try:
            if new_price:
                new_price = float(new_price)
            else:
                new_price = None

            if new_quantity:
                new_quantity = int(new_quantity)
            else:
                new_quantity = None

            update_product("data/products.csv", product_id, new_name, new_price, new_quantity)
            messagebox.showinfo("Success", "Product updated successfully!")
            update_window.destroy()
            show_products()
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    save_button = ttk.Button(
        update_window,
        text="Save Changes",
        command=save_updated_product
    )
    save_button.pack(pady=10)


def open_delete_product_window():
    delete_window = tk.Toplevel(root)
    delete_window.title("Delete Product")
    delete_window.geometry("400x200")
    product_id_label = ttk.Label(delete_window, text="Product ID:")
    product_id_label.pack(pady=5)
    product_id_entry = ttk.Entry(delete_window)
    product_id_entry.pack(pady=5)

    def confirm_delete_product():
        product_id = product_id_entry.get()

        if not messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this product?"):
            return
        
        try:
            delete_product("data/products.csv", product_id)
            messagebox.showinfo("Success", "Product deleted successfully!")
            delete_window.destroy()
            show_products()
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    delete_button = ttk.Button(delete_window, text="Delete Product", command=confirm_delete_product)
    delete_button.pack(pady=10)


def open_add_product_window():
    add_window = tk.Toplevel(root)
    add_window.title("Add Product")
    add_window.geometry("400x350")
    product_id_label = ttk.Label(add_window, text="Product ID:")
    product_id_label.pack(pady=5)
    product_id_entry = ttk.Entry(add_window)
    product_id_entry.pack(pady=5)
    product_name_label = ttk.Label(add_window, text="Product Name:")
    product_name_label.pack(pady=5)
    product_name_entry = ttk.Entry(add_window)
    product_name_entry.pack(pady=5)
    price_label = ttk.Label(add_window, text="Price:")
    price_label.pack(pady=5)
    price_entry = ttk.Entry(add_window)
    price_entry.pack(pady=5)
    quantity_label = ttk.Label(add_window, text="Quantity:")
    quantity_label.pack(pady=5)
    quantity_entry = ttk.Entry(add_window)
    quantity_entry.pack(pady=5)
    def save_product():
        product_id = product_id_entry.get()
        product_name = product_name_entry.get()
        price = price_entry.get()
        quantity = quantity_entry.get()
        try:
            price = float(price)
            quantity = int(quantity)
            add_product("data/products.csv", product_id, product_name, price, quantity)
            messagebox.showinfo("Success", "Product added successfully!")
            add_window.destroy()
            show_products()
        except ValueError as e:
            messagebox.showerror("Error", str(e))
    save_button = ttk.Button(add_window, text="Save Product", command=save_product)
    save_button.pack(pady=10)


def show_customers():
    clear_content()
    customers_label = ttk.Label(content_frame, text="Customers", font=("Helvetica", 20, "bold"))
    customers_label.pack(anchor="w", pady=5)

    search_frame = ttk.Frame(content_frame)
    search_frame.pack(anchor="w", pady=5)
    search_entry = ttk.Entry(search_frame)
    search_entry.pack(side="left", padx=5)
    search_button = ttk.Button(search_frame, text="Search")
    search_button.pack(side="left", padx=5)

    customers_table = ttk.Treeview(
        content_frame,
        columns=("ID", "Name", "Phone", "Email"),
        show="headings"
    )

    def search_customers():
        search_term = search_entry.get()
        matching_customers = search_customer("data/customers.csv", search_term)

        customers_table.delete(*customers_table.get_children())

        for customer in matching_customers:
            customers_table.insert(
                "",
                "end",
                values=(
                    customer["customer_id"],
                    customer["customer_name"],
                    customer["phone"],
                    customer["email"]
                )
            )
    search_button.config(command=search_customers)
 
    def show_all_customers():
        customers_table.delete(*customers_table.get_children())
        customers = read_customers_from_csv("data/customers.csv")

        for customer in customers:
            customers_table.insert(
                "",
                "end",
                values=(
                    customer["customer_id"],
                    customer["customer_name"],
                    customer["phone"],
                    customer["email"]
                )
            )

    customers_table.heading("ID", text="Customer ID")
    customers_table.heading("Name", text="Customer Name")
    customers_table.heading("Phone", text="Phone")
    customers_table.heading("Email", text="Email")
    customers_table.column("ID", width=100)
    customers_table.column("Name", width=150)
    customers_table.column("Phone", width=120)
    customers_table.column("Email", width=200)
    customers_table.pack(fill="both", expand=True, pady=10)
    customers = read_customers_from_csv("data/customers.csv")
    
    for customer in customers:
        customers_table.insert(
            "",
            "end",
            values=(
                customer["customer_id"],
                customer["customer_name"],
                customer["phone"],
                customer["email"]
            )
        )
    buttons_frame = ttk.Frame(content_frame)
    buttons_frame.pack(anchor="w", pady=5)
        
    show_all_button = ttk.Button(
        buttons_frame,
        text="Show All Customers",
        command=show_all_customers
    )
    show_all_button.pack(side="left", padx=5)
        
    add_customer_button = ttk.Button(
        buttons_frame,
        text="Add Customer",
        command=open_add_customer_window
    )
    add_customer_button.pack(side="left", padx=5)

    update_customer_button = ttk.Button(
        buttons_frame,
        text="Update Customer",
        command=open_update_customer_window
    )
    update_customer_button.pack(side="left", padx=5)

    delete_customer_button = ttk.Button(
        buttons_frame,
        text="Delete Customer",
        command=open_delete_customer_window
    )
    delete_customer_button.pack(side="left", padx=5)

        
def open_add_customer_window():
    add_window = tk.Toplevel(root)
    add_window.title("Add Customer")
    add_window.geometry("400x400")

    customer_id_label = ttk.Label(add_window, text="Customer ID:")
    customer_id_label.pack(pady=5)

    customer_id_entry = ttk.Entry(add_window)
    customer_id_entry.pack(pady=5)

    customer_name_label = ttk.Label(add_window, text="Customer Name:")
    customer_name_label.pack(pady=5)
    customer_name_entry = ttk.Entry(add_window)
    customer_name_entry.pack(pady=5)

    phone_label = ttk.Label(add_window, text="Phone:")
    phone_label.pack(pady=5)

    phone_entry = ttk.Entry(add_window)
    phone_entry.pack(pady=5)

    email_label = ttk.Label(add_window, text="Email:")
    email_label.pack(pady=5)

    email_entry = ttk.Entry(add_window)
    email_entry.pack(pady=5)

    def save_customer():
        customer_id = customer_id_entry.get()
        customer_name = customer_name_entry.get()
        phone = phone_entry.get()
        email = email_entry.get()

        try:
            add_customer("data/customers.csv", customer_id, customer_name, phone, email)
            messagebox.showinfo("Success", "Customer added successfully!")
            add_window.destroy()
            show_customers()
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    save_button = ttk.Button(
        add_window,
        text="Save Customer",
        command=save_customer
    )
    save_button.pack(pady=10)


def open_update_customer_window():
    update_window = tk.Toplevel(root)
    update_window.title("Update Customer")
    update_window.geometry("400x400")

    customer_id_label = ttk.Label(update_window, text="Customer ID:")
    customer_id_label.pack(pady=5)
    customer_id_entry = ttk.Entry(update_window)
    customer_id_entry.pack(pady=5)

    customer_name_label = ttk.Label(update_window, text="New Customer Name:")
    customer_name_label.pack(pady=5)
    customer_name_entry = ttk.Entry(update_window)
    customer_name_entry.pack(pady=5)

    phone_label = ttk.Label(update_window, text="New Phone:")
    phone_label.pack(pady=5)
    phone_entry = ttk.Entry(update_window)
    phone_entry.pack(pady=5)

    email_label = ttk.Label(update_window, text="New Email:")
    email_label.pack(pady=5)
    email_entry = ttk.Entry(update_window)
    email_entry.pack(pady=5)

    def save_customer():
        customer_id = customer_id_entry.get()
        updated_info = {}

        if customer_name_entry.get():
            updated_info["customer_name"] = customer_name_entry.get()

        if phone_entry.get():
            updated_info["phone"] = phone_entry.get()

        if email_entry.get():
            updated_info["email"] = email_entry.get()

        try:
            update_customer("data/customers.csv", customer_id, updated_info)
            messagebox.showinfo("Success", "Customer updated successfully!")
            update_window.destroy()
            show_customers()
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    save_button = ttk.Button(
        update_window,
        text="Update Customer",
        command=save_customer
    )
    save_button.pack(pady=10)


def open_delete_customer_window():
    delete_window = tk.Toplevel(root)
    delete_window.title("Delete Customer")
    delete_window.geometry("400x250")

    customer_id_label = ttk.Label(delete_window, text="Customer ID:")
    customer_id_label.pack(pady=5)

    customer_id_entry = ttk.Entry(delete_window)
    customer_id_entry.pack(pady=5)

    def confirm_delete_customer():
        customer_id = customer_id_entry.get()

        if not messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this customer?"):
            return
        try:
            delete_customer("data/customers.csv", customer_id)
            messagebox.showinfo("Success", "Customer deleted successfully!")
            delete_window.destroy()
            show_customers()
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    delete_button = ttk.Button(delete_window, text="Delete Customer", command=confirm_delete_customer)
    delete_button.pack(pady=10)


def show_orders():
    clear_content()

    orders_label = ttk.Label(content_frame, text="Orders", font=("Helvetica", 20, "bold"))
    orders_label.pack(anchor="w", pady=5)

    orders_table = ttk.Treeview(content_frame, columns=("Order ID", "Customer ID", "Product ID", "Quantity", "Date", "Status", "Total"), show="headings")
    orders_table.pack(fill="both", expand=True, pady=5)

    orders_scrollbar = ttk.Scrollbar(content_frame, orient="horizontal", command=orders_table.xview)
    orders_table.configure(xscrollcommand=orders_scrollbar.set)
    orders_scrollbar.pack(fill="x")

    orders_table.heading("Order ID", text="Order ID")
    orders_table.heading("Customer ID", text="Customer ID")
    orders_table.heading("Product ID", text="Product ID")
    orders_table.heading("Quantity", text="Quantity")
    orders_table.heading("Date", text="Date")
    orders_table.heading("Status", text="Status")
    orders_table.heading("Total", text="Total")

    orders_table.column("Order ID", width=90)
    orders_table.column("Customer ID", width=110)
    orders_table.column("Product ID", width=110)
    orders_table.column("Quantity", width=80)
    orders_table.column("Date", width=100)
    orders_table.column("Status", width=100)
    orders_table.column("Total", width=80)

    for order in read_orders_from_csv("data/orders.csv"):
        orders_table.insert("", "end", values=(order["order_id"], order["customer_id"], order["product_id"], order["quantity"], order["date"], order["status"], order["total"]))

    buttons_frame = ttk.Frame(content_frame)
    buttons_frame.pack(anchor="w", pady=5)

    create_order_button = ttk.Button(
        buttons_frame,
        text="Create Order",
        command=open_create_order_window
    )
    create_order_button.pack(side="left", padx=5)

    update_status_button = ttk.Button(
        buttons_frame,
        text="Update Order Status",
        command=open_update_order_status_window
    )
    update_status_button.pack(side="left", padx=5)

    cancel_order_button = ttk.Button(
        buttons_frame,
        text="Cancel Order",
        command=open_cancel_order_window
    )
    cancel_order_button.pack(side="left", padx=5)


def open_create_order_window():
    create_order_window = tk.Toplevel(root)
    create_order_window.title("Create Order")
    create_order_window.geometry("400x400")

    order_id_label = ttk.Label(create_order_window, text="Order ID:")
    order_id_label.pack(pady=5)
    order_id_entry = ttk.Entry(create_order_window)
    order_id_entry.pack(pady=5)

    customer_id_label = ttk.Label(create_order_window, text="Customer ID:")
    customer_id_label.pack(pady=5)
    customer_id_entry = ttk.Combobox(
        create_order_window,
        values=[customer["customer_id"] for customer in read_customers_from_csv("data/customers.csv")],
        state="readonly"
    )
    customer_id_entry.pack(pady=5)

    product_id_label = ttk.Label(create_order_window, text="Product ID:")
    product_id_label.pack(pady=5)
    product_id_entry = ttk.Combobox(
        create_order_window,
        values=[product["product_id"] for product in read_products_from_csv("data/products.csv")],
        state="readonly"
    )
    product_id_entry.pack(pady=5)

    quantity_label = ttk.Label(create_order_window, text="Quantity:")
    quantity_label.pack(pady=5)
    quantity_entry = ttk.Entry(create_order_window)
    quantity_entry.pack(pady=5)

    date_label = ttk.Label(create_order_window, text="Date (YYYY-MM-DD):")
    date_label.pack(pady=5)

    date_entry = ttk.Entry(create_order_window)
    date_entry.pack(pady=5)

    def save_order():
        customer_id = customer_id_entry.get()
        product_id = product_id_entry.get()
        quantity = quantity_entry.get()
        order_id = order_id_entry.get()
        date = date_entry.get()

        try:
            quantity = int(quantity)
            create_order("data/orders.csv", "data/customers.csv", "data/products.csv", order_id, customer_id, product_id, quantity,date, "Pending")
            messagebox.showinfo("Success", "Order created successfully!")
            create_order_window.destroy()
            show_orders()
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    save_button = ttk.Button(create_order_window, text="Create Order", command=save_order)
    save_button.pack(pady=10)


def open_update_order_status_window():
    update_status_window = tk.Toplevel(root)
    update_status_window.title("Update Order Status")
    update_status_window.geometry("400x300")

    order_id_label = ttk.Label(update_status_window, text="Order ID:")
    order_id_label.pack(pady=5)
    order_id_entry = ttk.Entry(update_status_window)
    order_id_entry.pack(pady=5)

    status_label = ttk.Label(update_status_window, text="New Status:")
    status_label.pack(pady=5)

    status_entry = ttk.Combobox(
        update_status_window,
        values=["Pending", "Processing", "Completed"],
        state="readonly"
    )
    status_entry.pack(pady=5)

    def save_updated_status():
        order_id = order_id_entry.get()
        new_status = status_entry.get()

        try:
            update_order_status("data/orders.csv", order_id, new_status)
            messagebox.showinfo("Success", "Order status updated successfully!")
            update_status_window.destroy()
            show_orders()
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    update_button = ttk.Button(update_status_window, text="Update Status", command=save_updated_status)
    update_button.pack(pady=10)


def open_cancel_order_window():
    cancel_order_window = tk.Toplevel(root)
    cancel_order_window.title("Cancel Order")
    cancel_order_window.geometry("400x200")

    order_id_label = ttk.Label(cancel_order_window, text="Order ID:")
    order_id_label.pack(pady=5)
    order_id_entry = ttk.Entry(cancel_order_window)
    order_id_entry.pack(pady=5)

    def confirm_cancel_order():
        order_id = order_id_entry.get()

        if not messagebox.askyesno("Confirm Cancel", "Are you sure you want to cancel this order?"):
            return

        try:
            cancel_order("data/orders.csv", order_id,"data/products.csv")
            messagebox.showinfo("Success", "Order canceled successfully!")
            cancel_order_window.destroy()
            show_orders()
        except ValueError as e:
            messagebox.showerror("Error", str(e))

    cancel_button = ttk.Button(cancel_order_window, text="Cancel Order", command=confirm_cancel_order)
    cancel_button.pack(pady=10)


def show_sales():
    clear_content()
    sales_label = ttk.Label(content_frame, text="Sales", font=("Helvetica", 20, "bold"))
    sales_label.pack(anchor="w", pady=5)

    daily_frame = ttk.LabelFrame(content_frame, text="Daily Sales Summary")
    daily_frame.pack(fill="x", padx=10, pady=10)

    date_label = ttk.Label(daily_frame, text="Date (YYYY-MM-DD):")
    date_label.pack(pady=5)

    date_entry = ttk.Entry(daily_frame)
    date_entry.pack(pady=5)

    def show_daily_sales():
        date = date_entry.get()

        try:
            summary = daily_sales_summary("data/orders.csv", date)

            messagebox.showinfo(
                "Daily Sales Summary",
                f"Date: {summary['date']}\n"
                f"Total Sales: {summary['total_sales']:.2f}\n"
                f"Total Orders: {summary['total_orders']}\n"
                f"Total Items Sold: {summary['total_items_sold']}"
            )

        except ValueError as e:
            messagebox.showerror("Error", str(e))

    daily_sales_button = ttk.Button(daily_frame, text="Show Daily Sales", command=show_daily_sales)
    daily_sales_button.pack(pady=10)

    def show_monthly_sales():
        month = month_entry.get()
        year = year_entry.get()

        try:
            month = int(month)
            year = int(year)

            summary = monthly_sales_summary("data/orders.csv", month, year)

            messagebox.showinfo(
                "Monthly Sales Summary",
                f"Month: {month}/{year}\n"
                f"Total Sales: {summary['total_sales']:.2f}\n"
                f"Total Orders: {summary['total_orders']}\n"
                f"Total Items Sold: {summary['total_items_sold']}"
            )

        except ValueError as e:
            messagebox.showerror("Error", str(e))

    monthly_frame = ttk.LabelFrame(content_frame, text="Monthly Sales Summary")
    monthly_frame.pack(fill="x", padx=10, pady=10)

    month_label = ttk.Label(monthly_frame, text="Month (1-12):")
    month_label.pack(pady=5)

    month_entry = ttk.Entry(monthly_frame)
    month_entry.pack(pady=5)

    year_label = ttk.Label(monthly_frame, text="Year (YYYY):")
    year_label.pack(pady=5)

    year_entry = ttk.Entry(monthly_frame)
    year_entry.pack(pady=5)

    monthly_sales_button = ttk.Button(monthly_frame, text="Show Monthly Sales", command=show_monthly_sales)
    monthly_sales_button.pack(pady=10)



dashboard_button = ttk.Button(sidebar_frame, text="Dashboard", command=show_dashboard)
dashboard_button.pack(fill="x", pady=5)

products_button = ttk.Button(sidebar_frame, text="Products", command=show_products)
products_button.pack(fill="x", pady=5)

customers_button = ttk.Button(sidebar_frame, text="Customers", command=show_customers)
customers_button.pack(fill="x", pady=5)

orders_button = ttk.Button(sidebar_frame, text="Orders", command=show_orders)
orders_button.pack(fill="x", pady=5)

sales_button = ttk.Button(sidebar_frame, text="Sales", command=show_sales)
sales_button.pack(fill="x", pady=5)

show_dashboard()
root.mainloop()
