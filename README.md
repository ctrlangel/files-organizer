# 🚀 Real-Time File Organizer (Universal Setup)

This is a real-time file monitor built with Python. It runs in the background watching your downloads directory and instantly organizes files by extension.

---

## 📋 How to Install and Run (Linux & Windows)

### Step 1: Install Dependencies
Open your Terminal (Linux) or Command Prompt/PowerShell (Windows) inside the project folder and run the appropriate command:

**On Windows:**
```bash
pip install -r requirements.txt
```

**On Linux:**
```bash
pip install -r requirements.txt --break-system-packages
```

---

### Step 2: Run the Application
Once the installation is complete, start the real-time background monitor by running:

```bash
python organizer.py
```

---

## 🎮 How to Use

* **Testing:** Keep the terminal open. Open your web browser and download any file (such as a `.pdf`, `.png`, or `.zip`). The script will instantly detect the file and move it to its designated organized folder inside your downloads directory.
* **Stopping:** Whenever you want to shut down the background monitor, click on the terminal window, type `stop`, and press **Enter**. The program will terminate safely.
