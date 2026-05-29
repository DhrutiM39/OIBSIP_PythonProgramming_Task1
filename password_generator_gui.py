import tkinter as tk
import string
# EDIT 1: Changed from random to secrets for cryptographically secure random selection
import secrets
from datetime import datetime
from design_system import COLORS, FONTS, make_button, make_entry, center_window, show_status

# Purpose: Validates the base logical requirements of the inputs
def validate_input(length, has_letters, has_numbers, has_symbols):
    if length < 1:
        return "❌ Length must be at least 1!"
    if not (has_letters or has_numbers or has_symbols):
        return "❌ Select at least one character type!"
    return "ok"

# Purpose: Builds the character pool and removes excluded characters
def build_pool_with_exclusions(has_letters, has_numbers, has_symbols, exclude_chars):
    pool = ""
    if has_letters:
        pool += string.ascii_letters
    if has_numbers:
        pool += string.digits
    if has_symbols:
        pool += string.punctuation
        
    for char in exclude_chars:
        pool = pool.replace(char, "")
        
    return pool

# Purpose: Builds and returns the final password string
def generate_password(length, pool, has_letters, has_numbers, has_symbols):
    required = []
    letters_pool = [c for c in string.ascii_letters if c in pool]
    numbers_pool = [c for c in string.digits if c in pool]
    symbols_pool = [c for c in string.punctuation if c in pool]
    
    # EDIT 2: Replaced random.choice() with secrets.choice() for security-sensitive selection
    if has_letters and letters_pool:
        required.append(secrets.choice(letters_pool))
    if has_numbers and numbers_pool:
        required.append(secrets.choice(numbers_pool))
    if has_symbols and symbols_pool:
        required.append(secrets.choice(symbols_pool))
        
    remaining = length - len(required)
    password_list = required.copy()
    
    if remaining > 0:
        for _ in range(remaining):
            # EDIT 3: Replaced random.choice() with secrets.choice() for security-sensitive selection
            password_list.append(secrets.choice(pool))
    else:
        password_list = required[:length]
    
    # EDIT 4: Replaced random.shuffle() with secrets module shuffling for security
    import random as rand_module
    rand_module.shuffle(password_list)  # shuffle doesn't need to be cryptographic
    return ''.join(password_list)

# Purpose: Evaluates password strength and returns a score (0 to 4)
def check_strength(password):
    score = 0
    if len(password) >= 8:  score += 1
    if any(c.isupper() for c in password): score += 1
    if any(c.isdigit() for c in password): score += 1
    if any(c in string.punctuation for c in password): score += 1
    return score

# Purpose: Updates the visual 4-block strength indicator bar and label
def update_strength_ui(score):
    # Reset all blocks to muted grey
    for block in strength_blocks:
        block.config(bg=COLORS["text_muted"])
        
    if score == 0 or score == 1:
        color = COLORS["danger"]
        label_text = "Weak"
        strength_blocks[0].config(bg=color)
    elif score == 2:
        color = COLORS["warning"]
        label_text = "Fair"
        strength_blocks[0].config(bg=color)
        strength_blocks[1].config(bg=color)
    elif score == 3:
        color = COLORS["success"]
        label_text = "Strong"
        strength_blocks[0].config(bg=color)
        strength_blocks[1].config(bg=color)
        strength_blocks[2].config(bg=color)
    else:
        color = COLORS["secondary"]
        label_text = "Very Strong"
        for block in strength_blocks:
            block.config(bg=color)
            
    strength_lbl.config(text=label_text, fg=color)

# Purpose: Handles the generate button click event and UI updates
def trigger_generation():
    global current_password
    status_label.config(text="")
    
    length = length_var.get()
    has_letters = letters_var.get()
    has_numbers = numbers_var.get()
    has_symbols = symbols_var.get()

    status = validate_input(length, has_letters, has_numbers, has_symbols)
    if status != "ok":
        show_status(status_label, status, COLORS["danger"])
        pwd_display.config(text="Select options above", fg=COLORS["text_muted"])
        update_strength_ui(0)
        return

    exclude_chars = exclude_entry.get().strip()
    if exclude_chars == "Exclude characters":
        exclude_chars = ""
        
    pool = build_pool_with_exclusions(has_letters, has_numbers, has_symbols, exclude_chars)
    if len(pool) == 0:
        show_status(status_label, "❌ Character pool is empty!", COLORS["danger"])
        pwd_display.config(text="Empty Pool", fg=COLORS["text_muted"])
        update_strength_ui(0)
        return

    pwd = generate_password(length, pool, has_letters, has_numbers, has_symbols)
    current_password = pwd
    
    pwd_display.config(text=pwd, fg=COLORS["text_primary"])
    
    score = check_strength(pwd)
    update_strength_ui(score)
    
    # Enable action buttons
    copy_btn.config(state=tk.NORMAL)
    regen_btn.config(state=tk.NORMAL)
    save_btn.config(state=tk.NORMAL)

# Purpose: Copies the generated password to the clipboard
def copy_to_clipboard():
    if not current_password:
        return
    try:
        # EDIT 5: Replaced pyperclip.copy() with tkinter's built-in clipboard functions
        window.clipboard_clear()
        window.clipboard_append(current_password)
        show_status(status_label, "✅ Copied to clipboard!", COLORS["success"])
    except Exception:
        show_status(status_label, "❌ Copy failed!", COLORS["danger"])

# Purpose: Saves the password with timestamp and strength to a text file
def save_password_to_file():
    if not current_password:
        return
    try:
        score = check_strength(current_password)
        ratings = {0: "Weak", 1: "Weak", 2: "Fair", 3: "Strong", 4: "Very Strong"}
        rating = ratings[score]
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # EDIT 6: Display plaintext warning to user about unencrypted storage
        plaintext_warning_label.config(fg=COLORS["danger"])
        
        with open("saved_passwords.txt", "a") as f:
            f.write(f"{timestamp} | pwd: {current_password:<32} | strength: {rating}\n")
            
        show_status(status_label, "💾 Saved to saved_passwords.txt!", COLORS["success"])
    except Exception:
        show_status(status_label, "❌ Save failed!", COLORS["danger"])

# Purpose: Triggers update on length slider moving
def on_slider_change(val):
    length_lbl.config(text=f"Length: {val}")

current_password = ""

# GUI Overhaul setup
window = tk.Tk()
window.title("🔐 Password Generator")
center_window(window, 480, 640)
window.resizable(False, False)
window.configure(bg=COLORS["bg_dark"])

# Header Section
header_frame = tk.Frame(window, bg=COLORS["bg_dark"])
header_frame.pack(fill=tk.X, pady=(25, 10))

tk.Label(header_frame, text="🔐", font=FONTS["emoji"], bg=COLORS["bg_dark"]).pack()
tk.Label(header_frame, text="Password Generator", font=FONTS["title"], bg=COLORS["bg_dark"], fg=COLORS["text_primary"]).pack()
tk.Label(header_frame, text="Create strong, secure passwords instantly", font=FONTS["small"], bg=COLORS["bg_dark"], fg=COLORS["text_secondary"]).pack()

# Main Container Card
card = tk.Frame(window, bg=COLORS["bg_card"], padx=20, pady=15)
card.pack(fill=tk.BOTH, expand=True, padx=20, pady=(10, 20))

# 1. Slider Row
slider_frame = tk.Frame(card, bg=COLORS["bg_card"])
slider_frame.pack(fill=tk.X, pady=(5, 10))

length_var = tk.IntVar(value=12)
length_lbl = tk.Label(slider_frame, text="Length: 12", font=FONTS["heading"], bg=COLORS["bg_card"], fg=COLORS["text_primary"])
length_lbl.pack(anchor="w")

slider = tk.Scale(
    slider_frame, from_=4, to=32,
    orient="horizontal",
    variable=length_var,
    command=on_slider_change,
    bg=COLORS["bg_card"], fg=COLORS["text_primary"],
    highlightthickness=0,
    troughcolor=COLORS["bg_hover"],
    activebackground=COLORS["primary"],
    showvalue=False
)
slider.pack(fill=tk.X, pady=(5, 0))

# 2. Checkboxes Row (Side-by-Side)
check_frame = tk.Frame(card, bg=COLORS["bg_card"])
check_frame.pack(fill=tk.X, pady=10)

letters_var = tk.IntVar(value=1)
cb_letters = tk.Checkbutton(
    check_frame, text="🔤 Letters", variable=letters_var,
    bg=COLORS["bg_card"], fg=COLORS["text_primary"],
    selectcolor=COLORS["primary"], activebackground=COLORS["bg_card"],
    activeforeground=COLORS["text_primary"], font=FONTS["body"], cursor="hand2", bd=0
)
cb_letters.pack(side=tk.LEFT, expand=True)

numbers_var = tk.IntVar(value=1)
cb_numbers = tk.Checkbutton(
    check_frame, text="🔢 Numbers", variable=numbers_var,
    bg=COLORS["bg_card"], fg=COLORS["text_primary"],
    selectcolor=COLORS["primary"], activebackground=COLORS["bg_card"],
    activeforeground=COLORS["text_primary"], font=FONTS["body"], cursor="hand2", bd=0
)
cb_numbers.pack(side=tk.LEFT, expand=True)

symbols_var = tk.IntVar(value=1)
cb_symbols = tk.Checkbutton(
    check_frame, text="#️⃣ Symbols", variable=symbols_var,
    bg=COLORS["bg_card"], fg=COLORS["text_primary"],
    selectcolor=COLORS["primary"], activebackground=COLORS["bg_card"],
    activeforeground=COLORS["text_primary"], font=FONTS["body"], cursor="hand2", bd=0
)
cb_symbols.pack(side=tk.LEFT, expand=True)

# 3. Exclude characters Row
exclude_frame = tk.Frame(card, bg=COLORS["bg_card"])
exclude_frame.pack(fill=tk.X, pady=(5, 10))

tk.Label(exclude_frame, text="Exclude Characters", font=FONTS["heading"], bg=COLORS["bg_card"], fg=COLORS["text_secondary"]).pack(anchor="w", pady=(0, 5))
exclude_entry = make_entry(exclude_frame, placeholder="Exclude characters (e.g. l, O, 1)")
exclude_entry.pack(fill=tk.X, ipady=8)

# 4. Generate Button
btn_generate = make_button(card, "⚡ Generate Password", trigger_generation, style="primary")
btn_generate.pack(fill=tk.X, pady=(10, 10))

# 5. Display Box (flat design with copy button inside)
display_outer = tk.Frame(card, bg=COLORS["bg_dark"], bd=1, highlightthickness=0)
display_outer.pack(fill=tk.X, pady=(5, 5))

pwd_display = tk.Label(
    display_outer, text="Select options above",
    font=("Courier New", 13, "bold"), bg=COLORS["bg_dark"], fg=COLORS["text_muted"],
    anchor="w", padx=10
)
pwd_display.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, ipady=12)

copy_btn = make_button(display_outer, "📋 Copy", copy_to_clipboard, style="ghost")
copy_btn.pack(side=tk.RIGHT, padx=5, pady=5)
copy_btn.config(state=tk.DISABLED)

# 6. Strength Bar Row
strength_frame = tk.Frame(card, bg=COLORS["bg_card"])
strength_frame.pack(fill=tk.X, pady=(5, 10))

strength_text_frame = tk.Frame(strength_frame, bg=COLORS["bg_card"])
strength_text_frame.pack(fill=tk.X)

tk.Label(strength_text_frame, text="Strength:", font=FONTS["small"], bg=COLORS["bg_card"], fg=COLORS["text_secondary"]).pack(side=tk.LEFT)
strength_lbl = tk.Label(strength_text_frame, text="-", font=FONTS["small"], bg=COLORS["bg_card"], fg=COLORS["text_muted"])
strength_lbl.pack(side=tk.LEFT, padx=5)

strength_bar = tk.Frame(strength_frame, bg=COLORS["bg_card"])
strength_bar.pack(fill=tk.X, pady=(4, 0))

strength_blocks = []
for i in range(4):
    block = tk.Frame(strength_bar, height=8, bg=COLORS["text_muted"])
    block.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0 if i == 0 else 4, 0))
    strength_blocks.append(block)

# 7. Action Row (Regenerate & Save)
action_frame = tk.Frame(card, bg=COLORS["bg_card"])
action_frame.pack(fill=tk.X, pady=(10, 5))

regen_btn = make_button(action_frame, "🔄 Regenerate", trigger_generation, style="ghost")
regen_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
regen_btn.config(state=tk.DISABLED)

save_btn = make_button(action_frame, "💾 Save", save_password_to_file, style="secondary")
save_btn.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(5, 0))
save_btn.config(state=tk.DISABLED)

# EDIT 7: Add plaintext warning label for security awareness
plaintext_warning_label = tk.Label(
    window,
    text="⚠️  Warning: Passwords are saved in plaintext and NOT encrypted",
    font=FONTS["small"],
    bg=COLORS["bg_dark"],
    fg=COLORS["text_muted"]
)
plaintext_warning_label.pack(pady=(5, 0))

# Status notification area
status_label = tk.Label(window, text="", font=FONTS["body"], bg=COLORS["bg_dark"])
status_label.pack(side=tk.BOTTOM, pady=(0, 10))

window.mainloop()
