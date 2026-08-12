import time
import os
import threading
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# --- FOLDER CONFIGURATION ---
SOURCE_DIR = os.path.expanduser("~/Downloads")

ORGANIZATION_RULES = {
    ".pdf": "Documents",
    ".docx": "Documents",
    ".txt": "Documents",
    ".zip": "Archives",
    ".rar": "Archives",
    ".png": "Images",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".mp4": "Videos",
    ".mp3": "Music"
}

is_running = True

# --- REAL-TIME FILE MONITOR ---
class FileHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        
        file_path = event.src_path
        _, extension = os.path.splitext(file_path)
        extension = extension.lower()

        if extension in ORGANIZATION_RULES:
            folder_name = ORGANIZATION_RULES[extension]
            destination_dir = os.path.join(SOURCE_DIR, folder_name)
            
            os.makedirs(destination_dir, exist_ok=True)
            new_path = os.path.join(destination_dir, os.path.basename(file_path))
            
            # Wait 1 second to ensure the file download is completely finished
            time.sleep(1) 
            try:
                os.rename(file_path, new_path)
                print(f"\n✈️ Moved: {os.path.basename(file_path)} -> {folder_name}/")
                print("Type 'stop' to shut down: ", end="", flush=True)
            except Exception as e:
                print(f"\n❌ Error moving file: {e}")

# --- KEYBOARD COMMAND MONITOR ---
def monitor_keyboard_input():
    global is_running
    while is_running:
        command = input("Type 'stop' to shut down: ").strip().lower()
        if command == "stop":
            print("\n🛑 Stopping the organizer...")
            is_running = False
            break

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    print(f"🔍 Sentinel active! Monitoring folder: {SOURCE_DIR}")
    
    event_handler = FileHandler()
    observer = Observer()
    observer.schedule(event_handler, SOURCE_DIR, recursive=False)
    observer.start()

    # Thread that waits for the user input without blocking the file organizer
    input_thread = threading.Thread(target=monitor_keyboard_input)
    input_thread.start()

    try:
        while is_running:
            time.sleep(1)
    except KeyboardInterrupt:
        pass
    finally:
        is_running = False
        observer.stop()
        observer.join()
        input_thread.join()
        print("🏁 Program terminated successfully.")
