# Password Generator 🔐

A secure and customizable Python desktop password generator with real-time strength verification, sleek dark-themed GUI, and clipboard capabilities.

---

## 📌 Objective
To create a local desktop application in Python that generates strong, cryptographically secure passwords based on user-defined constraints (length, character classes, character exclusions), checks their strength dynamically, and provides options to copy or save them safely.

---

## 🛠️ Tools Used
- **Language**: Python 3.7+
- **GUI Framework**: Tkinter (Python standard library)
- **Security Engine**: `secrets` module (cryptographically secure pseudo-random number generator)
- **Libraries**: `string`, `datetime`

---

## ⚡ Features
- **🔑 Custom Configuration** — Adjustable length (4 to 32 characters) and optional inclusion of letters, numbers, and symbols.
- **🛡️ Cryptographic Security** — Uses Python's standard `secrets` module instead of `random` to ensure passwords are cryptographically secure.
- **🚫 Character Exclusions** — Exclude specific character subsets (like `1, l, O, 0` or punctuation) to meet specific platform rules.
- **📊 Real-time Strength Meter** — Dynamically evaluates password strength and displays a visual 4-block color-coded rating (Weak, Fair, Strong, Very Strong).
- **📋 Clipboard Integration** — Easily copy generated passwords using a built-in clipboard utility with GUI confirmation.
- **💾 Local Storage Log** — Log passwords directly to `saved_passwords.txt` with timestamps and strength ratings. Includes a built-in warning reminding users that storage is in plaintext.

---

## 📝 Steps Performed
1. **Designed UI Components** — Created a custom design system (`design_system.py`) to manage unified color palettes, modern fonts, rounded inputs, and flat buttons.
2. **Built the GUI** — Developed the interface in `password_generator_gui.py` using Tkinter frames, sliders, entry forms, and checkbox variables.
3. **Programmed Security Logic** — Leveraged `secrets.choice` to draw character pools randomly and dynamically shuffle passwords securely.
4. **Added Evaluation Systems** — Coded standard criteria rules (checking uppercase, lowercase, numbers, and symbols) to score complexity from 0 to 4.
5. **Integrated Clipboard & Logging** — Programmed clipboard access operations and appended text data blocks to `saved_passwords.txt` upon user demand.

---

## 🚀 Installation & Run

### 📋 Prerequisites
- Python 3.7+ (comes with Tkinter built-in)

### 💻 Setup & Run

1. **Clone the Repository**
   ```bash
   git clone https://github.com/DhrutiM39/OIBSIP.git
   cd OIBSIP/Task1_Password_Generator
   ```

2. **Run the Project**
   Since all dependencies are part of the Python Standard Library, no external package installation is required.
   ```bash
   python password_generator_gui.py
   ```

---

## 🎮 How to Use
1. Use the horizontal slider to adjust the password length.
2. Check/uncheck character categories (Letters, Numbers, Symbols).
3. (Optional) Type any characters you want to avoid in the **Exclude Characters** field.
4. Click **⚡ Generate Password**.
5. View the generated password in the display bar and check its strength rating directly below.
6. Click **📋 Copy** to add it to your clipboard, or **💾 Save** to export it to `saved_passwords.txt`.

---

## 📁 Project Structure
```text
Task1_Password_Generator/
├── design_system.py            # Centralized styles, colors, fonts, and widget utilities
├── password_checker.py         # Standard rules for checking password strength
├── password_generator_gui.py   # Main entry point and Tkinter UI logic
└── README.md                   # This file
```

---

## 🎨 Theme Details
The application utilizes a dark-mode theme:
- **Background**: `#121212` (Dark charcoal)
- **Cards**: `#1e1e1e` (Sleek slate)
- **Accents**: `#3b82f6` (Vibrant blue)
- **Strength Alerts**:
  - **Weak**: Red (`#ef4444`)
  - **Fair**: Yellow/Orange (`#f59e0b`)
  - **Strong**: Green (`#10b981`)
  - **Very Strong**: Turquoise (`#06b6d4`)
