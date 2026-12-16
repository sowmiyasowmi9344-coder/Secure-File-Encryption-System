
from tkinter import *
from tkinter import filedialog, messagebox
from cryptography.fernet import Fernet, InvalidToken
import os

print("Program Started")

# Load encryption key
with open("secret.key", "rb") as key_file:
    key = key_file.read()

cipher = Fernet(key)

PASSWORD = "1234"
selected_file = ""


# -------------------------------
# ENCRYPT FUNCTION
# -------------------------------

def encrypt_file():

    if selected_file == "":
        messagebox.showwarning(
            "Warning",
            "Please select a file first"
        )
        return

    try:
        # Read original file
        with open(selected_file, "rb") as file:
            data = file.read()

        # Encrypt file data
        encrypted_data = cipher.encrypt(data)

        # Get folder and original filename
        folder = os.path.dirname(selected_file)
        original_filename = os.path.basename(selected_file)

        # Create encrypted filename
        encrypted_filename = original_filename + "_encrypted.enc"

        encrypted_file = os.path.join(
            folder,
            encrypted_filename
        )

        # Save encrypted data
        with open(encrypted_file, "wb") as file:
            file.write(encrypted_data)

        messagebox.showinfo(
            "Success",
            "File Encrypted Successfully!\n\n"
            + encrypted_file
        )

    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )


# -------------------------------
# DECRYPT FUNCTION
# -------------------------------

def decrypt_file():

    if selected_file == "":
        messagebox.showwarning(
            "Warning",
            "Please select an encrypted file first"
        )
        return

    try:
        # Read encrypted file
        with open(selected_file, "rb") as file:
            encrypted_data = file.read()

        # Decrypt file data
        decrypted_data = cipher.decrypt(encrypted_data)

        # Get folder and encrypted filename
        folder = os.path.dirname(selected_file)
        encrypted_filename = os.path.basename(selected_file)

        # Remove encryption suffix to get original filename
        suffix = "_encrypted.enc"

        if encrypted_filename.endswith(suffix):
            original_filename = encrypted_filename[:-len(suffix)]
        else:
            original_filename = "decrypted_file"

        # Ask user where to save the decrypted file
        decrypted_file = filedialog.asksaveasfilename(
            title="Save Decrypted File",
            initialdir=folder,
            initialfile="decrypted_" + original_filename,
            filetypes=[("All Files", "*.*")]
        )

        if not decrypted_file:
            return

        # Save decrypted data in binary format
        with open(decrypted_file, "wb") as file:
            file.write(decrypted_data)

        messagebox.showinfo(
            "Success",
            "File Decrypted Successfully!\n\n"
            + decrypted_file
        )

    except InvalidToken:
        messagebox.showerror(
            "Decryption Error",
            "Invalid encrypted file or incorrect secret key."
        )

    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )


# -------------------------------
# MAIN WINDOW
# -------------------------------

def open_main_window():

    global selected_file

    window = Tk()

    window.title(
        "Secure File Encryption System"
    )

    window.geometry(
        "600x450"
    )

    window.resizable(
        False,
        False
    )

    Label(
        window,
        text="Secure File Encryption & Decryption",
        font=("Arial", 18, "bold")
    ).pack(pady=30)

    file_label = Label(
        window,
        text="No File Selected",
        fg="blue",
        font=("Arial", 10)
    )

    file_label.pack()

    # Browse File Function
    def browse_file():

        global selected_file

        selected_file = filedialog.askopenfilename(
            title="Select a File",
            filetypes=[("All Files", "*.*")]
        )

        if selected_file:
            file_label.config(
                text=selected_file
            )

    Button(
        window,
        text="Browse File",
        width=20,
        font=("Arial", 14),
        command=browse_file
    ).pack(pady=15)

    Button(
        window,
        text="Encrypt File",
        width=20,
        font=("Arial", 14),
        command=encrypt_file
    ).pack(pady=10)

    Button(
        window,
        text="Decrypt File",
        width=20,
        font=("Arial", 14),
        command=decrypt_file
    ).pack(pady=10)

    Button(
        window,
        text="Exit",
        width=20,
        font=("Arial", 14),
        command=window.destroy
    ).pack(pady=10)

    window.mainloop()


# -------------------------------
# LOGIN FUNCTION
# -------------------------------

def check_login():

    if password_entry.get() == PASSWORD:

        login.destroy()

        open_main_window()

    else:

        messagebox.showerror(
            "Error",
            "Wrong Password"
        )


# -------------------------------
# LOGIN WINDOW
# -------------------------------

login = Tk()

login.title(
    "Login"
)

login.geometry(
    "350x250"
)

login.resizable(
    False,
    False
)

Label(
    login,
    text="Secure File Encryption",
    font=("Arial", 16, "bold")
).pack(pady=30)

Label(
    login,
    text="Enter Password"
).pack()

password_entry = Entry(
    login,
    show="*",
    width=25
)

password_entry.pack(pady=10)

Button(
    login,
    text="Login",
    width=15,
    command=check_login
).pack(pady=10)

login.mainloop()
