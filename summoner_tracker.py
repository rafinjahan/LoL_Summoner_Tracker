import tkinter as tk
from tkinter import ttk
import time
import os
from PIL import Image, ImageTk

# The base cooldowns in seconds
BASE_COOLDOWNS = {
    "Flash": 300,
    "Ignite": 180,
    "Teleport": 360,
    "Heal": 240,
    "Ghost": 210,
    "Barrier": 180,
    "Exhaust": 210,
    "Cleanse": 210,
    "Smite": 90,
    "Clarity": 240,
}

class SummonerTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("LoL Summoner Spell Tracker")
        self.root.geometry("700x450")
        
        # Set window icon
        try:
            icon_path = os.path.join(os.path.dirname(__file__), "Images", "App_Icon.jpeg")
            if os.path.exists(icon_path):
                icon_img = Image.open(icon_path)
                icon_photo = ImageTk.PhotoImage(icon_img)
                self.root.iconphoto(True, icon_photo)
        except Exception as e:
            print(f"Could not load app icon: {e}")
        
        # Make window always on top
        self.root.attributes('-topmost', True)
        
        # Make window semi-transparent (0.0 = invisible, 1.0 = opaque)
        self.root.attributes('-alpha', 0.8)
        
        # Optional: Remove window border (uncomment to enable)
        # self.root.overrideredirect(True)
        
        self.trackers = [] # List to store data for each row
        self.images = {}  # Store PhotoImage references (normal)
        self.dimmed_images = {}  # Store dimmed PhotoImage references
        
        # Load summoner spell images
        self.load_images()
        
        # Create headers
        tk.Label(root, text="Champion", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=5, pady=5)
        tk.Label(root, text="Spell 1", font=("Arial", 10, "bold")).grid(row=0, column=1, padx=5, pady=5)
        tk.Label(root, text="Timer 1", font=("Arial", 10, "bold")).grid(row=0, column=2, padx=5, pady=5)
        tk.Label(root, text="Spell 2", font=("Arial", 10, "bold")).grid(row=0, column=3, padx=5, pady=5)
        tk.Label(root, text="Timer 2", font=("Arial", 10, "bold")).grid(row=0, column=4, padx=5, pady=5)

        # Create 5 rows for enemies
        for i in range(5):
            self.create_row(i + 1)
            
        self.update_timers()

    def load_images(self):
        """Load and resize summoner spell images"""
        image_dir = os.path.join(os.path.dirname(__file__), "Images")
        button_size = (50, 50)
        
        for spell in BASE_COOLDOWNS.keys():
            image_path = os.path.join(image_dir, f"{spell}.jpeg")
            if os.path.exists(image_path):
                try:
                    img = Image.open(image_path)
                    img = img.resize(button_size, Image.Resampling.LANCZOS)
                    
                    # Store normal image
                    self.images[spell] = ImageTk.PhotoImage(img)
                    
                    # Create dimmed version (reduce brightness)
                    from PIL import ImageEnhance
                    enhancer = ImageEnhance.Brightness(img)
                    dimmed_img = enhancer.enhance(0.4)  # 40% brightness
                    self.dimmed_images[spell] = ImageTk.PhotoImage(dimmed_img)
                except Exception as e:
                    print(f"Error loading {spell}.jpeg: {e}")
                    self.images[spell] = None
                    self.dimmed_images[spell] = None
            else:
                self.images[spell] = None
                self.dimmed_images[spell] = None

    def create_row(self, row_idx):
        # Champion Name
        name_entry = tk.Entry(self.root, width=15)
        name_entry.grid(row=row_idx, column=0, padx=5, pady=5)
        name_entry.insert(0, f"Enemy {row_idx}")

        # Spell 1
        spell1_var = tk.StringVar(value="Flash")
        spell1_combo = ttk.Combobox(self.root, textvariable=spell1_var, values=list(BASE_COOLDOWNS.keys()), width=10, state="readonly")
        spell1_combo.grid(row=row_idx, column=1, padx=5, pady=5)
        
        # Create button with image
        btn1_frame = tk.Frame(self.root, width=60, height=60)
        btn1_frame.grid(row=row_idx, column=2, padx=5, pady=5)
        btn1_frame.grid_propagate(False)
        
        btn1 = tk.Button(btn1_frame, text="Ready", compound="center", bg="#90ee90", relief="raised")
        btn1.pack(fill="both", expand=True)
        
        # Spell 2
        spell2_var = tk.StringVar(value="Ignite")
        spell2_combo = ttk.Combobox(self.root, textvariable=spell2_var, values=list(BASE_COOLDOWNS.keys()), width=10, state="readonly")
        spell2_combo.grid(row=row_idx, column=3, padx=5, pady=5)
        
        # Create button with image
        btn2_frame = tk.Frame(self.root, width=60, height=60)
        btn2_frame.grid(row=row_idx, column=4, padx=5, pady=5)
        btn2_frame.grid_propagate(False)
        
        btn2 = tk.Button(btn2_frame, text="Ready", compound="center", bg="#90ee90", relief="raised")
        btn2.pack(fill="both", expand=True)

        # Store state
        tracker = {
            'spell1_var': spell1_var,
            'btn1': btn1,
            'end_time1': 0,
            'spell2_var': spell2_var,
            'btn2': btn2,
            'end_time2': 0,
            'spell1_name': spell1_var,
            'spell2_name': spell2_var
        }
        
        # Configure button commands
        btn1.config(command=lambda t=tracker, k='end_time1', v=spell1_var, b=btn1: self.start_timer(t, k, v, b))
        btn2.config(command=lambda t=tracker, k='end_time2', v=spell2_var, b=btn2: self.start_timer(t, k, v, b))
        
        # Update button images when spell changes
        spell1_combo.bind("<<ComboboxSelected>>", lambda e, b=btn1, v=spell1_var: self.update_button_image(b, v))
        spell2_combo.bind("<<ComboboxSelected>>", lambda e, b=btn2, v=spell2_var: self.update_button_image(b, v))
        
        # Set initial images
        self.update_button_image(btn1, spell1_var)
        self.update_button_image(btn2, spell2_var)
        
        # Add right-click to reset
        btn1.bind("<Button-3>", lambda e, t=tracker, k='end_time1', b=btn1, v=spell1_var: self.reset_timer(t, k, b, v))
        btn2.bind("<Button-3>", lambda e, t=tracker, k='end_time2', b=btn2, v=spell2_var: self.reset_timer(t, k, b, v))
        
        self.trackers.append(tracker)

    def update_button_image(self, button, spell_var):
        """Update button to show the spell image"""
        spell = spell_var.get()
        if spell in self.images and self.images[spell]:
            button.config(image=self.images[spell], compound="center")
        else:
            button.config(image='', compound="center")

    def start_timer(self, tracker, time_key, spell_var, button):
        spell = spell_var.get()
        cd = BASE_COOLDOWNS.get(spell, 0)
        tracker[time_key] = time.time() + cd
        self.update_buttons()

    def reset_timer(self, tracker, time_key, button, spell_var):
        tracker[time_key] = 0
        self.update_button_image(button, spell_var)
        self.update_buttons()

    def update_buttons(self):
        # Force an immediate update of the button text
        self.update_timers_logic()

    def update_timers(self):
        self.update_timers_logic()
        self.root.after(100, self.update_timers)

    def update_timers_logic(self):
        now = time.time()
        for tracker in self.trackers:
            self.update_single_button(tracker['btn1'], tracker['end_time1'], now, tracker['spell1_var'])
            self.update_single_button(tracker['btn2'], tracker['end_time2'], now, tracker['spell2_var'])

    def update_single_button(self, btn, end_time, now, spell_var):
        spell = spell_var.get()
        if end_time > now:
            # On cooldown - show dimmed image with timer
            remaining = int(end_time - now)
            if spell in self.dimmed_images and self.dimmed_images[spell]:
                btn.config(image=self.dimmed_images[spell], compound="center",
                          text=f"{remaining}s", bg="#333333", relief="sunken", 
                          fg="white", font=("Arial", 14, "bold"))
            else:
                btn.config(text=f"{remaining}s", bg="#ffcccb", relief="sunken", 
                          fg="white", font=("Arial", 12, "bold"))
        else:
            # Ready - show bright image
            if btn.cget("text") != "" or end_time > 0:
                if spell in self.images and self.images[spell]:
                    btn.config(image=self.images[spell], compound="center",
                              text="", bg="#90ee90", relief="raised", fg="black", font=("Arial", 9))
                else:
                    btn.config(text="", bg="#90ee90", relief="raised", fg="black", font=("Arial", 9))

if __name__ == "__main__":
    root = tk.Tk()
    app = SummonerTrackerApp(root)
    root.mainloop()
