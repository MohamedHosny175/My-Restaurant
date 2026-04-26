import tkinter as tk
from tkinter import messagebox

class RestaurantSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Management System")
        self.root.geometry("600x750")

        self.menu = {"Pizza": 150, "Burger": 120, "Coke": 30, "Salad": 50}
        self.addons = {"Extra Cheese": 20, "Spicy Sauce": 10, "Large Size": 30}
        
        self.tables = {
            "Table 1": {"status": "Available", "time_left": 0},
            "Table 2": {"status": "Reserved", "time_left": 25},
            "Table 3": {"status": "Available", "time_left": 0},
            "Table 4": {"status": "Reserved", "time_left": 15},
        }
        
        self.current_order = []

        # --- Menu Section ---
        tk.Label(root, text="Menu Items", font=("Arial", 14, "bold")).pack(pady=5)
        for item, price in self.menu.items():
            frame = tk.Frame(root)
            frame.pack(fill="x", padx=50)
            tk.Label(frame, text=f"{item} ({price} EGP)").pack(side="left")
            tk.Button(frame, text="Add", command=lambda i=item: self.add_item(i)).pack(side="right")

        # --- Add-ons Section ---
        tk.Label(root, text="Add-ons", font=("Arial", 12, "bold")).pack(pady=5)
        self.addon_var = tk.StringVar(root)
        self.addon_var.set("Select Add-on")
        addon_menu = tk.OptionMenu(root, self.addon_var, *self.addons.keys())
        addon_menu.pack()
        tk.Button(root, text="Apply Add-on to Selection", command=self.add_addon).pack(pady=5)

        # --- Tables Section ---
        tk.Label(root, text="Tables Status", font=("Arial", 14, "bold")).pack(pady=10)
        self.table_frame = tk.Frame(root)
        self.table_frame.pack()
        self.refresh_tables()

        # --- Order List ---
        tk.Label(root, text="Current Order", font=("Arial", 12, "bold")).pack(pady=5)
        self.order_listbox = tk.Listbox(root, height=8, width=50)
        self.order_listbox.pack(padx=20)

        tk.Button(root, text="Remove Selected", bg="red", fg="white", command=self.remove_item).pack(pady=5)

        self.total_label = tk.Label(root, text="Total: 0 EGP", font=("Arial", 14, "bold"))
        self.total_label.pack(pady=5)

        tk.Button(root, text="Checkout", bg="green", fg="white", font=("Arial", 12, "bold"), 
                  command=self.checkout).pack(pady=10, fill="x", padx=100)

    def refresh_tables(self):
        for widget in self.table_frame.winfo_children():
            widget.destroy()
        
        for name, info in self.tables.items():
            color = "green" if info["status"] == "Available" else "orange"
            text = f"{name}: {info['status']}"
            if info["time_left"] > 0:
                text += f" (Free in {info['time_left']}m)"
            
            tk.Label(self.table_frame, text=text, fg=color, font=("Arial", 10, "bold")).pack()

    def add_item(self, item):
        price = self.menu[item]
        self.current_order.append({"name": item, "price": price})
        self.order_listbox.insert(tk.END, f"{item} - {price} EGP")
        self.update_total()

    def add_addon(self):
        selected_idx = self.order_listbox.curselection()
        addon_name = self.addon_var.get()
        
        if selected_idx and addon_name in self.addons:
            idx = selected_idx[0]
            addon_price = self.addons[addon_name]
            
            self.current_order[idx]["name"] += f" + {addon_name}"
            self.current_order[idx]["price"] += addon_price
            
            new_text = f"{self.current_order[idx]['name']} - {self.current_order[idx]['price']} EGP"
            self.order_listbox.delete(idx)
            self.order_listbox.insert(idx, new_text)
            self.update_total()
        else:
            messagebox.showwarning("Warning", "Select an item from the list first!")

    def remove_item(self):
        selected_idx = self.order_listbox.curselection()
        if selected_idx:
            idx = selected_idx[0]
            self.order_listbox.delete(idx)
            self.current_order.pop(idx)
            self.update_total()

    def update_total(self):
        total = sum(item["price"] for item in self.current_order)
        self.total_label.config(text=f"Total: {total} EGP")

    def checkout(self):
        if not self.current_order:
            messagebox.showwarning("Empty", "No items added!")
            return
            
        total = sum(item["price"] for item in self.current_order)
        msg = f"Order Confirmed!\nTotal: {total} EGP\n\nYour order will be ready in 15 minutes."
        messagebox.showinfo("Receipt", msg)
        
        self.current_order = []
        self.order_listbox.delete(0, tk.END)
        self.update_total()

if __name__ == "__main__":
    root = tk.Tk()
    app = RestaurantSystem(root)
    root.mainloop()++-