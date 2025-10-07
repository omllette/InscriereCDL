import tkinter as tk

class CookieClicker:
    def __init__(self, root):
        self.cookies = 0
        self.cookies_per_click = 1
        self.upgrade_cost = 10
        self.upgrade_multiplier = 2

        self.root = root
        self.root.title("Cookie clicker")
        self.root.geometry("300x200")

        self.cookie_label = tk.Label(root, text=f"Cookies: {self.cookies}")
        self.cookie_label.pack(pady=10)
        
        self.click_button = tk.Button(root, text="Click for cookie",command = self.click_cookie)
        self.click_button.pack(pady=5)

        self.upgrade_button = tk.Button(root, text=f"Buy upgrade: {self.upgrade_cost}", command = self.buy_upgrade)
        self.upgrade_button.pack(pady=5)

        self.status_label = tk.Label(root, text=f"Cookies per click: {self.cookies_per_click}")
        self.status_label.pack(pady=10)

    def click_cookie(self):
        self.cookies += self.cookies_per_click
        self.update_display()

    def buy_upgrade(self):
        if self.cookies >= self.upgrade_cost:
            self.cookies -= self.upgrade_cost
            self.cookies_per_click *= self.upgrade_multiplier
            self.upgrade_cost *= 2
            self.update_display()
        else:
            self.status_label.config(text = "Not enough cookies")
    
    def update_display(self):
        self.cookie_label.config(text = f"Cookies: {self.cookies}")
        self.upgrade_button.config(text = f"Buy upgrade: {self.upgrade_cost}")
        self.status_label.config(text = f"Cookies per click: {self.cookies_per_click}")

root = tk.Tk()
game = CookieClicker(root)
root.mainloop()

