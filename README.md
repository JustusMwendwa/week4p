

This Python program demonstrates how to **read** from a file, **modify** its content, and **write** the result into a new file.  
It also includes **error handling** to manage cases where the file doesn’t exist or can’t be accessed.

---

## 🚀 Features
- Reads content from a user-specified file  
- Modifies the content (example: converts all text to uppercase)  
- Writes the modified content into a new file (`modified_<filename>`)  
- Handles errors gracefully:
  - File not found
  - Permission issues
  - Other unexpected exceptions

---

## ⚙️ How It Works
1. The user is prompted to enter the name of an existing file.  
2. The program reads the file’s content.  
3. The text is modified (to uppercase in this example).  
4. A new file named `modified_<filename>` is created with the modified content.  

---

## 📦 Requirements
- Python 3.x

---

## ▶️ Usage
1. Clone or download this project.  
2. Place a text file (e.g., `test.txt`) in the same folder as the script.  
3. Run the script:
   ```bash
   file.py
