# FaceCanvas Application

![Alt text](images/Presentation1.jpg)


Welcome to **FaceCanvas** — your personalized beauty assistant! This interactive desktop app helps users explore skincare routines, makeup tutorials, and product recommendations tailored to their preferences and budget.


## Features

- **Skin Prep Guidance:** Choose your skin type (Oily, Dry, Combination) and get customized skincare steps.
- **Makeup Tutorials:** Select from popular looks like Douyin, Soft Glam, Bold Glam, and Monochrome Blush, with step-by-step visual guides.
- **Product Picker:** Find makeup and skincare products based on your budget (Low, Mid, High) with detailed info and prices.

---

## Motivation

In a world flooded with unrealistic trends and social media pressure, **FaceCanvas** empowers users to follow routines that truly suit them and make them feel confident — without the stress of keeping up with every new fad.

---

## Installation & Usage

1. Make sure you have Python installed on your system.
2. Install required libraries:

   ```bash
   pip install pillow

  
## OOP CONCEPTS USED
Inheritance (Base and Derived Classes)
Created abstract base classes (BaseSection, SkinPrepBase, MakeupLookBase, ProductCategoryBase) to define common behavior.
Derived concrete classes (e.g., OilySkinPrep, DouyinLook) that inherit and extend functionality. Polymorphism (Method Overriding)

Polymorphism:
Used polymorphism via the display_content() method, which behaves differently across subclasses.
Each subclass (e.g., DrySkinPrep, BoldGlamLook) provides its own implementation.

Encapsulation (Data Hiding)
Grouped related data and methods into classes (e.g., FaceCanvasApp, ProductCategoryBase).
Used private variables (e.g., self.current_steps, self.step_index) to track state internally.

## Tools & Libraries
Tkinter: For the GUI framework
Pillow: For image processing and display
Git: Version control and collaboration

## How It Works (Brief)
Choose a category: Skin Prep, Makeup Tutorials, or Product Picker.
Follow prompts to select skin type, makeup look, or budget and category.
View step-by-step instructions, images, and product details tailored to your choices.

## Contributing
Feel free to open issues or submit pull requests for improvements, bug fixes, or new features!

## License
This project is licensed under the [Your License Here] — please do not use or distribute without permission.

## Contact
Created by Ifra Asif
GitHub Profile
