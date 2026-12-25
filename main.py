from tkinter import filedialog, ttk

import customtkinter as ctk
import pandas as pd
from PIL import Image, ImageTk

import cleaning

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class CSVCleanerApp:
    def __init__(self, window):
        self.window = window
        self.df = None
        self.sort_state = {}

        self.window.title("CSV Cleaner")
        self.icon_img = ImageTk.PhotoImage(Image.open("icon.png"))
        self.window.iconphoto(True, self.icon_img)
        self.window.geometry("1250x650")

        self._build_top_bar()
        self._build_table()
        self._build_action_buttons()

    # UI stuff
    def _build_top_bar(self):
        self.top_frame = ctk.CTkFrame(self.window, fg_color="transparent")
        self.top_frame.pack(fill="x", padx=20, pady=(20, 10))

        self.title_label = ctk.CTkLabel(self.top_frame, text="")
        self.title_label.pack(side="left")

        self.status_label = ctk.CTkLabel(self.window, text="No file loaded.", text_color="gray70")
        self.status_label.pack(pady=(0, 10))

    def _build_table(self):
        self.table_frame = ctk.CTkFrame(self.window)
        self.table_frame.pack(fill="both", expand=True, padx=20, pady=(0, 10))

        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Treeview",
            background="#2b2b2b",
            foreground="white",
            fieldbackground="#2b2b2b",
            rowheight=25,
            borderwidth=0,
        )
        style.configure(
            "Treeview.Heading",
            background="#1f6aa5",
            foreground="white",
            font=("Segoe UI", 10, "bold"),
        )
        style.map("Treeview", background=[("selected", "#144870")])

        self.placeholder_frame = ctk.CTkFrame(self.table_frame, fg_color="transparent")
        self.placeholder_frame.pack(fill="both", expand=True)

        self.placeholder_btn = ctk.CTkButton(
            self.placeholder_frame,
            text="Select File",
            command=self.pick_file,
            width=280,
            height=60,
            font=ctk.CTkFont(size=16, weight="bold"),
        )
        self.placeholder_btn.place(relx=0.5, rely=0.5, anchor="center")

        self.tree = ttk.Treeview(self.table_frame)

    def _build_action_buttons(self):
        self.btn_frame = ctk.CTkFrame(self.window, fg_color="transparent")
        self.btn_frame.pack(fill="x", padx=20, pady=(0, 20))

        self.remove_dupes_btn = self._make_action_button("Remove Duplicates", self.run_remove_duplicates)
        self.handle_missing_btn = self._make_action_button("Handle Missing", self.run_handle_missing)
        self.clean_text_btn = self._make_action_button("Clean Text", self.run_clean_text)
        self.export_csv_btn = self._make_action_button("Export CSV", self.export_csv)

        self.action_buttons = [
            self.remove_dupes_btn,
            self.handle_missing_btn,
            self.clean_text_btn,
            self.export_csv_btn,
        ]

        for btn in self.action_buttons:
            btn.pack(side="left", padx=(0, 10), pady=8)
            btn.pack_forget()

    def _make_action_button(self, text, command):
        return ctk.CTkButton(self.btn_frame, text=text, command=command, width=160)

    # Helper methods
    def refresh_table(self):
        self.tree.delete(*self.tree.get_children())
        for row in self.df.itertuples(index=False):
            self.tree.insert("", "end", values=row)

    def show_buttons(self):
        for btn in self.action_buttons:
            btn.pack(side="left", padx=(0, 10), pady=8)

    # Core logic
    def pick_file(self):
        path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
        if not path:
            return

        try:
            self.df = pd.read_csv(path)
        except Exception as e:
            self.status_label.configure(text=f"Error loading file: {e}", text_color="#e06c75")
            return

        self.placeholder_frame.pack_forget()
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        self.tree["columns"] = list(self.df.columns)
        self.tree["show"] = "headings"
        for col in self.df.columns:
            self.tree.heading(col, text=col, command=lambda c=col: self.sort_by_column(c))

        self.refresh_table()
        self.status_label.configure(text=f"Loaded {len(self.df)} rows.", text_color="gray70")
        self.show_buttons()

    def run_remove_duplicates(self):
        self.df, message = cleaning.remove_duplicates(self.df)
        self.status_label.configure(text=message, text_color="gray70")
        self.refresh_table()

    def run_handle_missing(self):
        self.df, message = cleaning.handle_missing(self.df)
        self.status_label.configure(text=message, text_color="gray70")
        self.refresh_table()

    def run_clean_text(self):
        self.df, message = cleaning.clean_text(self.df)
        self.status_label.configure(text=message, text_color="gray70")
        self.refresh_table()

    def sort_by_column(self, col):
        ascending = self.sort_state.get(col, True)
        self.df = self.df.sort_values(by=col, ascending=ascending)
        self.sort_state[col] = not ascending
        self.refresh_table()

    def export_csv(self):
        path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV files", "*.csv")])
        if path:
            self.df.to_csv(path, index=False)
            self.status_label.configure(text="File exported.", text_color="#98c379")


if __name__ == "__main__":
    window = ctk.CTk()
    app = CSVCleanerApp(window)
    window.mainloop()
