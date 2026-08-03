#  Password Manager

A simple and lightweight **CLI Password Manager** built with **Python** and **SQLite**.

This project allows users to securely store, view, update, and delete their passwords using a local database.

---

## Features

✅ Create user accounts  
✅ User authentication system  
✅ Store application passwords  
✅ View saved passwords  
✅ Update existing passwords  
✅ Delete individual passwords  
✅ Delete account and all stored data  
✅ SQLite database integration  

---

## 📸 Preview

```
==============================
       PASSWORD MANAGER
==============================

1. Create account
2. Add password
3. Show passwords
4. Update password
5. Delete password
6. Delete account
7. Exit

==============================
```

---

# Technologies

| Technology | Usage |
|------------|-------|
| Python | Main programming language |
| sqlite3 | Database connection |



---

#  Installation

### 1. Clone the repository

```bash
git clone https://github.com/shayanrsln/password-manager.git
```

---

### 2. Enter project directory

```bash
cd password-manager
```

---

### 3. Run the application

```bash
python3 main.py
```

---

#  Usage

## Create Account

Create your personal account:

```
Username: dante
Password: ********
```

---

## Add Password

Save a new password:

```
Application: Instagram
Password: mypassword123
```

---

## Show Passwords

View saved credentials:

```
========== SAVED PASSWORDS ==========

📱 App      : instagram
🔑 Password : mypassword123

=====================================
```

---

## Update Password

Change an existing password by entering:

```
Application name
New password
Confirmation
```

---

## Delete Password

Choose the password ID:

```
========== YOUR PASSWORDS ==========

🆔 ID: 1   📱 App: instagram
🆔 ID: 2   📱 App: github

====================================

Enter ID:
```
---

#  Security Notes

⚠️ This project is currently for learning purposes.

Current version stores passwords as plain text.

For real-world usage, improvements should include:

- Password hashing (`bcrypt`, `argon2`)
- Encryption of stored passwords
- Master password system
- Secure key management

---

#  Future Improvements

Planned features:

- [ ] Password encryption
- [x] Password generator
- [ ] Search passwords
- [ ] Better terminal UI
- [ ] Export / Import backup
- [ ] Password strength checker
- [ ] GUI version using PyQt
- [ ] Automatic password copy

---

#  Author

Created by **Shayan**

A learning project focused on:

- Python
- SQLite
- Database design
- Software structure

---
# ACCKNOWLEDGEMENT
- Special thanks to my suppervisor *amirhoosein ranjbar* 
---
#  License

This project is open-source and available for educational purposes.