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
        self.bg_label = tk.Label(self.root)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.show_main_menu()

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

    def set_background(self, image_path):
        try:
            img = Image.open(image_path)
            img = img.resize((750, 750))
            bg_img = ImageTk.PhotoImage(img)
            self.bg_label.config(image=bg_img)
            self.bg_label.image = bg_img
        except FileNotFoundError:
            messagebox.showerror("Error", f"Background not found:\n{image_path}")

    def clear_window(self):
        for widget in self.root.winfo_children():
            if widget != self.bg_label:
                widget.destroy()

    # ---------------- MAIN MENU ----------------
    def show_main_menu(self):
        self.clear_window()
        self.set_background(self.main_bg_path)

        tk.Label(self.root, text="Welcome to FACE CANVAS", font=("Arial", 20, "bold"),
                 bg="#b91a67", fg="white").pack(pady=40)

        tk.Button(self.root, text="💧 Skin Prep", font=("Arial", 16, "bold"),
                  command=self.skin_prep_menu, bg="#fce4ec").pack(pady=20)
        tk.Button(self.root, text="💄 Makeup Tutorials", font=("Arial", 16, "bold"),
                  command=self.makeup_tutorial_menu, bg="#f8bbd0").pack(pady=20)
        tk.Button(self.root, text="🛍 Product Picker", font=("Arial", 16, "bold"),
                  command=self.product_picker_menu, bg="#f48fb1").pack(pady=20)

    # ---------------- SKIN PREP ----------------
    # --- Skin Prep Menu ---
    def skin_prep_menu(self):
        self.clear_window()
        skin_prep_bg_path = os.path.join(self.downloads_folder, "skin_prep_bg.png")
        self.set_background(skin_prep_bg_path)

        tk.Label(self.root, text="Choose Your Skin Type", font=("Arial", 20, "bold"), bg="#ffffff").pack(pady=20)

        tk.Button(self.root, text="Oily Skin", command=self.show_oily_skin_prep, font=("Arial", 14)).pack(pady=5)
        tk.Button(self.root, text="Dry Skin", command=self.show_dry_skin_prep, font=("Arial", 14)).pack(pady=5)
        tk.Button(self.root, text="Combination Skin", command=self.show_combination_skin_prep, font=("Arial", 14)).pack(pady=5)

        tk.Button(self.root, text="Back", command=self.main_menu, font=("Arial", 12)).pack(pady=20)

    # --- Oily Skin ---
    def show_oily_skin_prep(self):
        self.clear_window()
        oily_skin_bg_path = os.path.join(self.downloads_folder, "oily_skin_bg.png")
        self.set_background(oily_skin_bg_path)

        tk.Label(self.root, text="Oily Skin Prep", font=("Arial", 20, "bold"), bg="#ffffff").pack(pady=10)

        steps = [
            "1. Wash your face with a gentle foaming cleanser.",
            "2. Use an alcohol-free toner to balance oil levels.",
            "3. Apply a lightweight, oil-free moisturizer.",
            "4. Use a mattifying primer before makeup.",
            "5. Always finish with oil-control sunscreen."
        ]
        for step in steps:
            tk.Label(self.root, text=step, font=("Arial", 14), bg="#ffffff", anchor="w", justify="left").pack(pady=5, padx=20, anchor="w")

        tk.Button(self.root, text="Back", command=self.skin_prep_menu, font=("Arial", 12)).pack(pady=20)

    # --- Dry Skin ---
    def show_dry_skin_prep(self):
        self.clear_window()
        dry_skin_bg_path = os.path.join(self.downloads_folder, "dry_skin_bg.png")
        self.set_background(dry_skin_bg_path)

        tk.Label(self.root, text="Dry Skin Prep", font=("Arial", 20, "bold"), bg="#ffffff").pack(pady=10)

        steps = [
            "1. Cleanse with a hydrating cream cleanser.",
            "2. Gently pat skin dry, leaving it slightly damp.",
            "3. Apply a rich moisturizer with hyaluronic acid or ceramides.",
            "4. Add a nourishing face oil to lock in hydration.",
            "5. Use a moisturizing sunscreen daily."
        ]
        for step in steps:
            tk.Label(self.root, text=step, font=("Arial", 14), bg="#ffffff", anchor="w", justify="left").pack(pady=5, padx=20, anchor="w")

        tk.Button(self.root, text="Back", command=self.skin_prep_menu, font=("Arial", 12)).pack(pady=20)

    # --- Combination Skin ---
    def show_combination_skin_prep(self):
        self.clear_window()
        combo_skin_bg_path = os.path.join(self.downloads_folder, "combination_skin_bg.png")
        self.set_background(combo_skin_bg_path)

        tk.Label(self.root, text="Combination Skin Prep", font=("Arial", 20, "bold"), bg="#ffffff").pack(pady=10)

        steps = [
            "1. Use a gentle gel cleanser to avoid over-drying.",
            "2. Apply toner only to oily areas (like the T-zone).",
            "3. Use a lightweight moisturizer on the whole face.",
            "4. Apply richer cream to dry areas if needed.",
            "5. Always use sunscreen suitable for combination skin."
        ]
        for step in steps:
            tk.Label(self.root, text=step, font=("Arial", 14), bg="#ffffff", anchor="w", justify="left").pack(pady=5, padx=20, anchor="w")

        tk.Button(self.root, text="Back", command=self.skin_prep_menu, font=("Arial", 12)).pack(pady=20)





    # ---------------- MAKEUP TUTORIALS ----------------
    def makeup_tutorial_menu(self):
        self.clear_window()

        tk.Label(self.root, text="Select your SLAY look:", font=("Arial", 14, "bold"),
                 bg="#b91a67", fg="white").place(x=260, y=30)

        self.makeup_options = ["Douyin", "Bold Glam", "Soft Glam", "Monochrome Blush"]
        self.selected_look = tk.StringVar(value=self.makeup_options[0])

        dropdown = tk.OptionMenu(self.root, self.selected_look, *self.makeup_options)
        dropdown.config(bg="#f4c2c2", font=("Arial", 10))
        dropdown.place(x=300, y=70)

        self.image_label = tk.Label(self.root, bg="#b91a67")
        self.image_label.place(x=175, y=120)

        self.result_label = tk.Label(self.root, text="", font=("Arial", 12),
                                     bg="#ffffff", wraplength=300, justify="center")
        self.result_label.place(x=230, y=540)

        tk.Button(self.root, text="Show My Look", command=self.show_look,
                  bg="#f4c2c2", font=("Arial", 12, "bold")).place(x=310, y=100)

        self.prev_button = tk.Button(self.root, text="⬅ Previous", command=self.previous_step, bg="#ffe4e1")
        self.next_button = tk.Button(self.root, text="Next ➡", command=self.next_step, bg="#ffe4e1")

        tk.Button(self.root, text="Back", command=self.show_main_menu).place(x=350, y=700)

    def show_look(self):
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

        self.next_button.place(x=420, y=600)
        self.prev_button.place(x=280, y=600)

    def show_image(self, image_path):
        try:
            img = Image.open(image_path)
            img = img.resize((400, 400))
            img_tk = ImageTk.PhotoImage(img)
            self.image_label.config(image=img_tk)
            self.image_label.image = img_tk
        except FileNotFoundError:
            messagebox.showerror("Image Not Found", f"Could not find image:\n{image_path}")

    def show_step(self):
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
        if self.step_index < len(self.current_steps) - 1:
            self.step_index += 1
            self.show_step()
        else:
            messagebox.showinfo("Complete", "You're all done! 💅✨")

    def previous_step(self):
        if self.step_index > 0:
            self.step_index -= 1
            self.show_step()

    # ---------------- PRODUCT PICKER ----------------
    # ---------------- PRODUCT PICKER ----------------
    def product_picker_menu(self):
        self.clear_window()

        # Set Product Picker background (make sure product_picker_bg.png exists in Downloads)
        product_picker_bg_path = os.path.join(self.downloads_folder, "product_picker_bg.png")
        self.set_background(product_picker_bg_path)

        tk.Label(self.root, text="Select Your Budget", font=("Helvetica", 18, "bold"), bg="white").pack(pady=20)

        tk.Button(self.root, text="Low", font=("Helvetica", 14), width=15, height=2,
                  command=lambda: self.select_budget("Low")).pack(pady=10)

        tk.Button(self.root, text="Mid", font=("Helvetica", 14), width=15, height=2,
                  command=lambda: self.select_budget("Mid")).pack(pady=10)

        tk.Button(self.root, text="High", font=("Helvetica", 14), width=15, height=2,
                  command=lambda: self.select_budget("High")).pack(pady=10)

        tk.Button(self.root, text="Back", font=("Helvetica", 14), command=self.show_main_menu).pack(pady=20)

    def select_budget(self, budget):
        self.selected_budget = budget
        self.select_category()

    def select_category(self):
        self.clear_window()

        # Optional: Add separate background for category selection
        category_bg_path = os.path.join(self.downloads_folder, "category_picker_bg.png")
        if os.path.exists(category_bg_path):
            self.set_background(category_bg_path)

        tk.Label(self.root, text=f"Budget Selected: {self.selected_budget}", font=("Helvetica", 16, "bold")).pack(pady=20)
        tk.Label(self.root, text="What do you want to find?", font=("Helvetica", 18, "bold")).pack(pady=20)

        tk.Button(self.root, text="Makeup", font=("Helvetica", 14), width=15, height=2,
                  command=lambda: self.show_products("Makeup")).pack(pady=10)

        tk.Button(self.root, text="Skincare", font=("Helvetica", 14), width=15, height=2,
                  command=lambda: self.show_products("Skincare")).pack(pady=10)

        tk.Button(self.root, text="Back", font=("Helvetica", 14), command=self.product_picker_menu).pack(pady=20)

    


    def show_products(self, category):
        self.clear_window()

        # Show budget-specific background
        bg_path = os.path.join(self.downloads_folder, f"{self.selected_budget.lower()}_product_bg.png")
        if os.path.exists(bg_path):
            self.set_background(bg_path)

        tk.Label(self.root, text=f"Products for {category} ({self.selected_budget} Budget)",
                 font=("Helvetica", 18, "bold"), bg="white").pack(pady=10)

        # Folder path for products
        folder_name = f"{self.selected_budget.lower()}_{category.lower()}"
        product_folder = os.path.join(self.downloads_folder, folder_name)

        # Product info dictionary (example, update names/prices to match your files)
        product_info = product_info = {
    # Low Makeup products
    "otwoo waterproof concealer.jpeg": {"name": "Otwoo Waterproof Concealer", "price": "1500 PKR"},
    "o two o primer.jpeg": {"name": "O Two O Primer", "price": "1000 PKR"},
    "irenedа eyeshadow matte 4 shades.jpeg": {"name": "Ireneda Eyeshadow Matte 4 Shades", "price": "2300 PKR"},
    "ireneda 3 color liquid lipstick set matte.jpeg": {"name": "IRENEDA 3 Color Liquid Lipstick Set Matte", "price": "1300 PKR"},
    "irenedа smudge proof liquid eyeshadow.jpeg": {"name": "Ireneda Smudge Proof Liquid Eyeshadow", "price": "750 PKR"},
    "ireneda precision eyebrow pencil.jpeg": {"name": "IRENEDA Precision Eyebrow Pencil", "price": "400 PKR"},
    "pinkflash pallete.jpeg": {"name": "Pinkflash Palette", "price": "2600 PKR"},
    "ohmyshow shimmer highlighter.jpeg": {"name": "Ohmyshow Shimmer Highlighter", "price": "950 PKR"},
    "pink flash nude blush.jpeg": {"name": "Pink Flash Nude Blush", "price": "700 PKR"},

    # Low Skincare products
    "neutrogena anti-pore facewash.jpeg": {"name": "Neutrogena Anti-Pore Facewash", "price": "1500 PKR"},
    "neutrogena oil free acne cleanser.jpeg": {"name": "Neutrogena Oil Free Acne Cleanser", "price": "1700 PKR"},
    "bnb rice kit - brightening skincare.jpeg": {"name": "BNB Rice Kit - Brightening Skincare", "price": "3000 PKR"},
    "dermive oil free mosturizer.jpeg": {"name": "DermiVe Oil Free Moisturizer", "price": "1000 PKR"},
    "organic travellers brightheining mosturizer.jpeg": {"name": "Organic Travellers Brightening Moisturizer", "price": "1200 PKR"},
    "her toner.jpeg": {"name": "HER Toner", "price": "1200 PKR"},
    "esteline sunscreen.jpeg": {"name": "Esteline Sunscreen", "price": "1100 PKR"},
    "saeed ghani sunclock vitamin-c.jpeg": {"name": "Saeed Ghani Sunblock Vitamin-C", "price": "700 PKR"},

    
    # High Skincare products
    "cosrx advanced snail 92 all in one crea.jpeg": {"name": "COSRX Advanced Snail 92 All in One Cream", "price": "6500 PKR"},
    "beauty of jonsens sunscreen.jpeg": {"name": "Beauty of Jonsens Sunscreen", "price": "5500 PKR"},
    "anua heart-leaf pore control cleanser.jpeg": {"name": "Anua Heart-Leaf Pore Control Cleanser", "price": "4500 PKR"},
    "biodance collagen mask.jpeg": {"name": "BIODANCE Collagen Mask", "price": "3500 PKR"},
    "anua - heartleaf 77 clear pad.jpeg": {"name": "ANUA Heartleaf 77 Clear Pad", "price": "7500 PKR"},
    "someybim retinol.jpeg": {"name": "SOMEYBIM Retinol", "price": "10000 PKR"},
    "anua nicinamaide.jpeg": {"name": "ANUA Nicinamide", "price": "4300 PKR"},
    "centella retinol.jpeg": {"name": "CENTELLA Retinol", "price": "7300 PKR"},

    # High Makeup products
    "givenchy prisme lare powderr.jpeg": {"name": "Givenchy Prisme Lare Powder", "price": "15000 PKR"},
    "hoola blush cremes.jpeg": {"name": "HOOLA Blush Cremes", "price": "6800 PKR"},
    "dior forever (3).jpeg": {"name": "DIOR Forever (3)", "price": "16000 PKR"},
    "dior foundation.jpeg": {"name": "DIOR Foundation", "price": "18000 PKR"},
    "dior backstage 4 color palette.jpeg": {"name": "DIOR Backstage 4 Color Palette", "price": "12500 PKR"},
    "nyx buttermelt bronzer.jpeg": {"name": "NYX Buttermelt Bronzer", "price": "4800 PKR"},
    "charlotte tilbury.jpeg": {"name": "Charlotte Tilbury", "price": "9000 PKR"},
    "charlotte tilbury blush.jpeg": {"name": "Charlotte Tilbury Blush", "price": "7600 PKR"},
    "charlotte tilbury heart pallete.jpeg": {"name": "Charlotte Tilbury Heart Palette", "price": "4900"},  # No price given
    "nyx matte buttercreme lipstain.jpeg": {"name": "NYX Matte Buttercreme Lipstain", "price": "5300"},
    "kylie beauty liftergloss.jpeg": {"name": "Kylie Beauty Lifter Gloss", "price": "7300"},
    "fentyl beauty plumpshiner gloss.jpeg": {"name": "Fentyl Beauty Plumpshiner Gloss", "price": "11000"},

    # Mid Makeup products
    "revlon lip polish.jpeg": {"name": "REVLON Lip Polish", "price": "3400 PKR"},
    "nars light reflecting foundation.jpeg": {"name": "NARS Light Reflecting Foundation", "price": "3600 PKR"},
    "nars blush.jpeg": {"name": "NARS Blush", "price": "2300 PKR"},
    "sheglam cupid creme.jpeg": {"name": "Sheglam Cupid Creme", "price": "2200 PKR"},
    "sheglam mascara.jpeg": {"name": "Sheglam Mascara", "price": "1700 PKR"},
    "elf primer.jpeg": {"name": "ELF Primer", "price": "2800 PKR"},
    "tower 28 swipe hydrating concealer.jpeg": {"name": "Tower 28 Swipe Hydrating Concealer", "price": "1850 PKR"},
    "pixi lip stick.jpeg": {"name": "Pixi Lip Stick", "price": "2800 PKR"},
    "lumi matte super stay maybelline.jpeg": {"name": "Lumi Matte Super Stay Maybelline", "price": "2500 PKR"},
    "liftergloss maybelline.jpeg": {"name": "Liftergloss Maybelline", "price": "1500 PKR"},
    "saie blush.jpeg": {"name": "SAIE Blush", "price": "1950 PKR"},
    "kiko lipgloss.jpeg": {"name": "KIKO Lipgloss", "price": "1400 PKR"},
    "rhode lippeptide.jpeg": {"name": "RHODE Lippeptide", "price": "2600 PKR"},

    # Mid Skincare products
    "cotton candy lip sleeping mask.jpeg": {"name": "Cotton Candy Lip Sleeping Mask", "price": "2700 PKR"},
    "bioderma skincare.jpeg": {"name": "Bioderma Skincare", "price": "2300 PKR"},
    "cerave sunscreen.jpeg": {"name": "CeraVe Sunscreen", "price": "2500 PKR"},
    "lip hydration sleeping mask.jpeg": {"name": "Lip Hydration Sleeping Mask", "price": "2500 PKR"},
    "eyerepair creme.jpeg": {"name": "Eye Repair Creme", "price": "2300 PKR"},
    "cerave moisturizing creme.jpeg": {"name": "CeraVe Moisturizing Creme", "price": "5300 PKR"},
    "foaming cleanser cerave.jpeg": {"name": "Foaming Cleanser CeraVe", "price": "5400 PKR"},
    "cetaphil oilskin cleanser.jpeg": {"name": "Cetaphil Oilskin Cleanser", "price": "5300 PKR"},
    "ordinary hyaluronic acid.jpeg": {"name": "The Ordinary Hyaluronic Acid", "price": "4800 PKR"},
    "the ordinary glycolic acid toner.jpeg": {"name": "The Ordinary Glycolic Acid Toner", "price": "3900 PKR"},
}




        # Scrollable frame setup
        canvas = tk.Canvas(self.root, width=700, height=500, bg="white")
        scrollbar = tk.Scrollbar(self.root, orient="vertical", command=canvas.yview)
        scroll_frame = tk.Frame(canvas, bg="white")

        scroll_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True, padx=10)
        scrollbar.pack(side="right", fill="y")

        # Load and display all product images with info
        for filename in os.listdir(product_folder):
            if filename.lower().endswith((".jpg", ".jpeg")):
                img_path = os.path.join(product_folder, filename)
                try:
                    img = Image.open(img_path)
                    img = img.resize((150, 150))
                    img_tk = ImageTk.PhotoImage(img)
                except Exception as e:
                    print(f"Error loading image {filename}: {e}")
                    continue

                frame = tk.Frame(scroll_frame, bg="white", pady=10)
                frame.pack(fill="x")

                label_img = tk.Label(frame, image=img_tk, bg="white")
                label_img.image = img_tk
                label_img.pack(side="left", padx=10)

                info = product_info.get(filename.lower(), {"name": "Unknown Product", "price": "N/A"})
                text = f"{info['name']}\nPrice: {info['price']}"
                label_info = tk.Label(frame, text=text, font=("Helvetica", 14), bg="white", justify="left")
                label_info.pack(side="left", padx=10)

        tk.Button(self.root, text="Back", font=("Helvetica", 14), command=self.select_category).pack(pady=10)


def main():
    root = tk.Tk()
    app = FaceCanvasApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

