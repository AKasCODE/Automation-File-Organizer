from pathlib import Path
from datetime import datetime
import shutil

core={"Image":['.jpg', '.jpeg', '.png'],
      "Video":['.mp4','.mkv'],
      "Audio":['.mp3'],
      "Document":['.pdf', '.docx','.txt', '.pptx']}

def log(message):
    current_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("logs.txt",'a') as f:
        f.write(f"[{current_time}] {message}\n")

def move_file(file,destination):
    try:
        destination.mkdir(exist_ok=True)
        destination_path=destination/file.name
        count=1
        renamed=False
        while destination_path.exists():
            renamed=True
            new_name=f"{file.stem}_{count}{file.suffix}"
            destination_path=destination/new_name
            count+=1
        
        shutil.move(file,destination_path)
        if renamed:
            log(f"{file.name} renamed to -> {new_name}")
        log(f"{destination_path.name} Moved to -> {destination_path.parent.name}")
    
    except Exception as error:
        print("Error moving ",file.name)
        log(f"ERROR: -> {error}")


source=Path("test")
files=source.iterdir()
for file in files:
    moved=False

    if file.is_dir():
        continue

    extension = file.suffix.lower()
    for folder,extentions in core.items():
        if extension in extentions:
            destination=source/folder
            move_file(file,destination)
            moved=True
            break
    if not moved:
        destination=source/"Other"
        move_file(file,destination)
    