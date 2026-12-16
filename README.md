# 🔒 Secure File Encryption and Decryption System

## 📖 Project Overview

The Secure File Encryption and Decryption System is a Python-based cybersecurity mini project developed to protect files from unauthorized access.

The application uses the **Fernet symmetric encryption algorithm** from the Python Cryptography library to securely encrypt and decrypt files.

It provides a simple Graphical User Interface (GUI) using Tkinter, allowing users to select files and perform encryption and decryption easily.

## ✨ Features

- Secure file encryption and decryption.
- Supports text files and image files.
- Supports different file types through binary file handling.
- Uses Fernet symmetric encryption.
- Simple and user-friendly graphical interface.
- Restores the original file after successful decryption.
- Uses a secret key for encryption and decryption.

## 🛠️ Technologies Used

- Python
- Tkinter
- Cryptography Library
- Fernet Encryption Algorithm
- File Handling
- Binary File Handling

## 📂 Project Structure

```text
Secure-File-Encryption-System/
│
├── app_v2.py
├── app.py
├── encrypt.py
├── decrypt.py
├── generate_key.py
├── .gitignore
└── README.md
```

## 🚀 How to Run the Project

### 1. Install Python

Install Python on your system.

### 2. Install the Required Library

Open the terminal and execute:

```bash
pip install cryptography
```

### 3. Run the Application

Execute the following command:

```bash
python app_v2.py
```

### 4. Use the Application

- Select a file from your computer.
- Choose the encryption option to encrypt the selected file.
- Select the encrypted file when you want to decrypt it.
- Choose the decryption option.
- Access the restored original file.

## ⚙️ How It Works

1. The user selects a file through the GUI.
2. The application reads the file in binary mode.
3. The Fernet algorithm encrypts the file data using a secret key.
4. The encrypted data is saved as a file.
5. During decryption, the encrypted data is read.
6. Fernet decrypts the data using the corresponding secret key.
7. The original file is restored.

## 🎯 Project Purpose

This project demonstrates the practical implementation of symmetric encryption in Python.

It helps understand cryptographic concepts, secure file handling, binary data processing, and GUI development.

## 📚 Learning Outcomes

- Understanding symmetric encryption.
- Learning the Fernet encryption algorithm.
- Implementing file encryption and decryption.
- Understanding binary file handling.
- Developing a GUI application using Tkinter.
- Applying cybersecurity concepts in a practical project.

## 👩‍💻 Author

**Sowmiya**

B.E. Computer Science and Engineering  
Specialization: Cyber Security

GitHub: [sowmiyasowmi9344-coder](https://github.com/sowmiyasowmi9344-coder)

---

**Thank you for visiting my project!**
```

