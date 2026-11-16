import keyboard
import os
from time import sleep
from PIL import ImageGrab, Image
from pynput import mouse as pymouse
from datetime import date
from pathlib import Path

def returnTrue() -> True: return True
def waitForKeyPress(key) -> None:
    while True:
        sleep(0.01)
        if keyboard.is_pressed(key):
            break
def waitForMousePress() -> None:
    def on_click(x, y, button, pressed):
        if button == pymouse.Button.left and not pressed:
            return False

    while True:
        sleep(0.1)
        with pymouse.Listener(on_click=on_click) as listener:
            listener.join()
        break
def tryToGrabAnImage(name, path, attempts=8, timeToSleep=0.5) -> bool | None:
    for i in range(attempts):
        image = ImageGrab.grabclipboard()
        if isinstance(image, Image.Image):
            print(f"Saving {name}.png...", flush=True)
            image.save(f'{path}/{name}.png')
            return True
        else:
            print(f"{i+1}: Can't find an image.", end=" ", flush=True)
            sleep(timeToSleep)
            continue
    print()
def parsePath(path, picturesPath) -> str:
    if path == "":
        path = str(picturesPath)

    if path[-1] == "/":
        path = path[:-1]

    return path
def parseProjectName(projectName) -> str:
    if projectName == "":
        projectName = f"{date.today()}-untitled"
    return projectName
def getPath() -> Path | None:
    home = Path.home()
    paths = [home / "Pictures", 
             home / "Images", 
             home / "OneDrive" / "Pictures", 
             home / "Pictures", 
             home / "Изображения",]

    onedrive = os.getenv("OneDrive") or os.getenv("OneDriveConsumer")
    if onedrive:
        paths.insert(0, Path(onedrive) / "Pictures")

    for path in paths:
        if path.is_dir():
            return path
    return False
    
def main() -> None:
    picturesPath = getPath()

    projectName = input("Enter your project name: ") # math4 or phys_L8
    projectName = parseProjectName(projectName)
    
    path = input(f"Enter desired path to save images [{picturesPath}]: ")
    path = parsePath(path, picturesPath)

    print(f"First photo will be named as {projectName}-1.png") # math4-1.png

    counter = 0
    print("- Press Win+Shift+S to start!")
    while True:
        counter += 1
        waitForKeyPress(["win", "shift", "s"])
        waitForMousePress()
        print("Click registered.", end=" ", flush=True)

        sleep(0.5)
        tryToGrabAnImage(f"{projectName}-{counter}", path)
        print("Waiting for a new photo...", flush=True)


main()

# print(os.getenv("OneDrive"))