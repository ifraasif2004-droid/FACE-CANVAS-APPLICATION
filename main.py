#!/usr/bin/env python3
"""
FACE CANVAS - Makeup Tutorial Application
Main entry point for the GUI application
"""

import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import sys

class FaceCanvasApp:
    def __init__(self, root):
        self.root = root
        self.root.title("FACE CANVAS")
        self.root.geometry("750x750")
        self.root.resizable(False, False)
        
        # Initialize variables
        self.step_index = 0
        self.current_steps = []
        self.current_folder = ""
        
        self.setup_folders()
        self.setup_ui()
        self.set_background(self.main_bg_path)
        
    def setup_folders(self):
        """Setup folder paths and background image paths"""
        self.downloads_folder = os.path.join(os.path.expanduser("~"), "Downloads")
        self.douyin_folder = os.path.join(self.downloads_folder, "douyin")
        self.softglam_folder = os.path.join(self.downloads_folder, "soft_glam")
        self.boldglam_folder = os.path.join(self.downloads_folder, "bold_glam")
        self.monoblush_folder = os.path.join(self.downloads_folder, "monochrome_blush")

        # Background images
        self.main_bg_path = os.path.join(self.downloads_folder, "main_bg.png")
        self.douyin_bg_path = os.path.join(self.douyin_folder, "douyin_bg.png")
        self.softglam_bg_path = os.path.join(self.softglam_folder, "soft_glam_bg.png")
        self.boldglam_bg_path = os.path.join(self.boldglam_folder, "bold_glam_bg.png")
        self.monoblush_bg_path = os.path.join(self.monoblush_folder, "monochrome_blush_bg.png")

        # Step lists for each makeup look
        self.douyin_steps = [
            "contour.png", "blush look.png", "concealer.png", "lipstickk.png",
            "eyeliner.png", "highlighter.png", "powder.png"
        ]

        self.softglam_steps = [
            "contour.png", "blush.png", "concealer.png", "lipstick.png",
            "eyeliner.png", "highlighter.png", "powder.png"
        ]

        self.boldglam_steps = [
            "contour.png", "concealer.png", "bronzer.png", "highlighter.png",
            "lipliner.png", "lisptick.png", "powder.png"
        ]

        self.monoblush_steps = [
            "concealer.png", "contour.png", "bronzer.png", "eyeliner.png",
            "powder.png", "lipliner.png", "lipstick.png", "highlighter.png"
        ]

    def setup_ui(self):
        """Setup the user interface elements"""
        # Background label
        self.bg_label = tk.Label(self.root)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        # Main title
        self.title_label = tk.Label(
            self.root, 
            text="Select your SLAY look:", 
            font=("Arial", 14, "bold"), 
            bg="#b91a67", 
            fg="white"
        )
        self.title_label.place(x=260, y=30)

        # Makeup options dropdown
        self.makeup_options = [
            "Natural Glow", "Bold Glam", "Soft Glam", 
            "Smokey Eye", "Monochrome Blush", "Douyin"
        ]
        self.selected_look = tk.StringVar(value=self.makeup_options[0])

        self.dropdown = tk.OptionMenu(self.root, self.selected_look, *self.makeup_options)
        self.dropdown.config(bg="#f4c2c2", font=("Arial", 10))
        self.dropdown.place(x=300, y=70)

        # Image display area
        self.image_label = tk.Label(self.root, bg="#b91a67")
        self.image_label.place(x=175, y=120)

        # Result/instruction label
        self.result_label = tk.Label(
            self.root, 
            text="", 
            font=("Arial", 12), 
            bg="#ffffff",
            wraplength=300,
            justify="center"
        )
        self.result_label.place(x=230, y=540)

        # Buttons
        self.select_button = tk.Button(
            self.root, 
            text="Show My Look", 
            command=self.show_look, 
            bg="#f4c2c2", 
            font=("Arial", 12, "bold"),
            cursor="hand2"
        )
        self.select_button.place(x=310, y=100)

        self.prev_button = tk.Button(
            self.root, 
            text="⬅ Previous", 
            command=self.previous_step, 
            bg="#ffe4e1",
            cursor="hand2"
        )
        
        self.next_button = tk.Button(
            self.root, 
            text="Next ➡", 
            command=self.next_step, 
            bg="#ffe4e1",
            cursor="hand2"
        )

    def set_background(self, image_path):
        """Load and set background image"""
        try:
            img = Image.open(image_path)
            img = img.resize((750, 750))
            bg_img = ImageTk.PhotoImage(img)
            self.bg_label.config(image=bg_img)
            self.bg_label.image = bg_img  # Keep a reference
        except FileNotFoundError:
            messagebox.showerror("Error", f"Background not found:\n{image_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Could not load background:\n{str(e)}")

    def show_image(self, image_path):
        """Load and display makeup step image"""
        try:
            img = Image.open(image_path)
            img = img.resize((400, 400))
            img_tk = ImageTk.PhotoImage(img)
            self.image_label.config(image=img_tk)
            self.image_label.image = img_tk  # Keep a reference
        except FileNotFoundError:
            messagebox.showerror("Image Not Found", f"Could not find image:\n{image_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Could not load image:\n{str(e)}")

    def show_step(self):
        """Display current makeup step"""
        if 0 <= self.step_index < len(self.current_steps):
            file_path = os.path.join(self.current_folder, self.current_steps[self.step_index])
            self.show_image(file_path)
            step_name = self.current_steps[self.step_index].replace(".png", "").replace("_", " ").title()
            self.result_label.config(text=f"Step {self.step_index + 1}: {step_name}")
        else:
            self.result_label.config(text="You're all done! 💅✨")
            self.image_label.config(image='')
            self.image_label.image = None

    def next_step(self):
        """Move to next makeup step"""
        if self.step_index < len(self.current_steps) - 1:
            self.step_index += 1
            self.show_step()
        else:
            messagebox.showinfo("Complete", "You're all done! 💅✨")

    def previous_step(self):
        """Move to previous makeup step"""
        if self.step_index > 0:
            self.step_index -= 1
            self.show_step()

    def show_look(self):
        """Display selected makeup look and setup navigation"""
        look = self.selected_look.get()
        self.step_index = 0

        if look == "Douyin":
            self.current_folder = self.douyin_folder
            self.current_steps = self.douyin_steps
            final_path = os.path.join(self.douyin_folder, "douyin_final_look.png")
            self.set_background(self.douyin_bg_path)
            self.show_image(final_path)
            self.result_label.config(text="You're going for: Douyin 💖\nReady to start?")

        elif look == "Soft Glam":
            self.current_folder = self.softglam_folder
            self.current_steps = self.softglam_steps
            final_path = os.path.join(self.softglam_folder, "soft_glam_final_look.png")
            self.set_background(self.softglam_bg_path)
            self.show_image(final_path)
            self.result_label.config(text="You're going for: Soft Glam 💖\nReady to start?")

        elif look == "Bold Glam":
            self.current_folder = self.boldglam_folder
            self.current_steps = self.boldglam_steps
            final_path = os.path.join(self.boldglam_folder, "bold_glam_final_look.png")
            self.set_background(self.boldglam_bg_path)
            self.show_image(final_path)
            self.result_label.config(text="You're going for: Bold Glam 💖\nReady to start?")

        elif look == "Monochrome Blush":
            self.current_folder = self.monoblush_folder
            self.current_steps = self.monoblush_steps
            final_path = os.path.join(self.monoblush_folder, "monochrome_blush_final_look.png")
            self.set_background(self.monoblush_bg_path)
            self.show_image(final_path)
            self.result_label.config(text="You're going for: Monochrome Blush 💖\nReady to start?")

        else:
            self.set_background(self.main_bg_path)
            self.result_label.config(text=f"You're going for: {look} 💖\n(Tutorial coming soon!)")
            self.image_label.config(image='')
            self.image_label.image = None
            self.next_button.place_forget()
            self.prev_button.place_forget()
            return

        # Show navigation buttons for available looks
        self.next_button.place(x=420, y=600)
        self.prev_button.place(x=280, y=600)

    def run(self):
        """Start the application"""
        self.root.mainloop()


def main():
    """Main function to run the Face Canvas application"""
    try:
        # Create the main window
        root = tk.Tk()
        
        # Create and run the application
        app = FaceCanvasApp(root)
        app.run()
        
    except Exception as e:
        messagebox.showerror("Application Error", f"An error occurred: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()