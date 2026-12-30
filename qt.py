from PyQt6.QtCore import QSize, QThread, pyqtSignal
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QPushButton, 
    QLabel, QLineEdit, QVBoxLayout, 
    QWidget, QPlainTextEdit, QCheckBox, 
    QGridLayout, QFileDialog, QHBoxLayout
)
import keyboard
import os
import subprocess
import sys
from time import sleep
from PIL import ImageGrab, Image
from pynput import mouse as pymouse
from pathlib import Path
from datetime import date
import re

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
def parseProjectName(projectName: str) -> str:
    if projectName == "":
        projectName = f"{date.today()}-untitled"
    return projectName
def parsePath(path: str, calculatedPath: str) -> str:
    if path == "":
        path = str(calculatedPath)

    if path[-1] == "/":
        path = path[:-1]

    return path
def waitForKeyPress(key: list | str) -> None: # array = list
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
def revealFolder(path: str) -> str | None:
    # Check if the folder exists
    if not os.path.isdir(path):
        return f"Folder not found: '{path}' is not a valid directory."
    try:
        # Determine the OS and run the corresponding command
        if sys.platform == "win32":
            # Windows: Use 'explorer' command
            os.startfile(path)
        elif sys.platform.startswith("linux"):
            # Linux: Use 'xdg-open' (works for any desktop environment)
            subprocess.run(["xdg-open", path], check=True)
        elif sys.platform == "darwin":
            # macOS: Use 'open' command
            subprocess.run(["open", path], check=True)
        else:
            writeToLog(f"Unsupported OS: {sys.platform}")
    except subprocess.CalledProcessError as e:
        return f"Failed to open folder: {e.output}"
def correctPath(data: dict) -> str:
    path = parsePath(data["inputPath"], data["calculatedPath"]) # нужен self для открытия папки

    if data["doSaveToProjectFolder"]:
        path = path + "/" + data["projectName"]
        return path
# Function to display the icon. 
# Because --onefile in compiler makes only 1 file there is not place for icon ->
# it needs temp place to exist. This makes another parameter in the compiler: --add-data "pysaver-img.ico;."
# Then it's places into temporary space called _MEIPASS. Function below determines whether program is run as python.exe script or an .exe file.
# If .exe -> redefine path to the temporary space "sys._MEIPASS"
def resourcePathForIcon(relative_path): 
    if hasattr(sys, '_MEIPASS'):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

class MainWindow(QMainWindow):
    def setMainParams(self):
        self.worker = None
        self.checkboxSaveToProjectFolderIsChecked = True

        self.setWindowTitle("Retrieve screen and save it automatically")
        self.setMinimumSize(QSize(500, 500)) # размеры окна
        self.setWindowIcon(QIcon(resourcePathForIcon("pysaver-img.ico")))
    def addUIName(self):
        self.labelName = QLabel("Enter the name of the project:")
        self.inputName = QLineEdit()
    def addUIPath(self):
        self.labelPath = QLabel("Enter desired path to hold project's pictures:")
        
        self.path_layout = QHBoxLayout() # для объединения с кнопкой Обзор...
        self.inputPath = QLineEdit() 
        brouseButton = QPushButton("Обзор…")
        brouseButton.clicked.connect(self.chooseDirectory)

        self.path_layout.addWidget(self.inputPath)
        self.path_layout.addWidget(brouseButton)

        self.path = str(getPath())
        if self.path is not False:
            self.inputPath.setPlaceholderText(str(self.path))
    def addUISavePhotosToSubfolderCheckbox(self):
        self.checkboxSaveToProjectFolder = QCheckBox("Save photos to the subfolder inside the path")
        self.checkboxSaveToProjectFolder.click()
        self.checkboxSaveToProjectFolder.clicked.connect(self.checkboxSaveToProjectFolderClicked)
    def addUILogs(self):
        self.plainTextEditLogs = QPlainTextEdit()
        self.plainTextEditLogs.setReadOnly(True)
    def add4UIControlButtons(self):
        self.buttons = QGridLayout()
        self.buttons.setSpacing(6)

        # Up Left ←↑
        self.buttonUndo = QPushButton("Undo last photo")
        self.buttonUndo.clicked.connect(self.__undoLastPhoto)

        # Down Left ←↓
        self.buttonStart = QPushButton("Start!")
        self.buttonStart.setCheckable(True)
        self.buttonStart.clicked.connect(self.__startRegistering)

        # Up Right ↑→
        self.buttonPreview = QPushButton("Preview last photo")
        self.buttonPreview.clicked.connect(self.__previewLastPhoto)

        # Down Right ↓→
        self.buttonStop = QPushButton("Stop")
        self.buttonStop.clicked.connect(self.__stopRegistering)

        # todo: в for loop
        for button in [self.buttonUndo, self.buttonStart, self.buttonPreview, self.buttonStop]:
            button.setFixedHeight(40)

        self.buttons.addWidget(self.buttonUndo, 0, 0)
        self.buttons.addWidget(self.buttonStart, 1, 0)
        self.buttons.addWidget(self.buttonPreview, 0, 1)
        self.buttons.addWidget(self.buttonStop, 1, 1)
    def addUIRevealFolderInFileExplorer(self):
        # At the bottom ↓
        self.buttonReveal = QPushButton("Reveal folder in File Explorer")
        self.buttonReveal.clicked.connect(self.__buttonRevealFolder)
    def composeObjectsIntoLayout(self):
        self.layout = QVBoxLayout()
        self.layout.addWidget(self.labelName, 0)
        self.layout.addWidget(self.inputName, 0)
        self.layout.addWidget(self.labelPath, 0)
        self.layout.addLayout(self.path_layout, 0)
        self.layout.addWidget(self.checkboxSaveToProjectFolder, 0)
        self.layout.addWidget(self.plainTextEditLogs, 1)  
        self.layout.addLayout(self.buttons, 0)
        self.layout.addWidget(self.buttonReveal, 0)
    #def addUI(self):
    def __init__(self):
        super().__init__()
        self.setMainParams()

        ## UI
        self.addUIName()
        self.addUIPath()
        self.addUISavePhotosToSubfolderCheckbox()
        self.addUILogs()

        #### Control buttons 
        self.add4UIControlButtons()

        #### Open folder in file explorer
        self.addUIRevealFolderInFileExplorer()

        self.composeObjectsIntoLayout()

        container = QWidget() # elements container
        container.setLayout(self.layout)

        # Central widget as Window.
        self.setCentralWidget(container)

    def writeToLog(self, message):
        self.plainTextEditLogs.appendPlainText(message)
    def chooseDirectory(self):
        start_dir = self.inputPath.text().strip() or ""  # Если уже есть путь, открыть с него
        directory = QFileDialog.getExistingDirectory(
            self,
            "Выберите каталог",
            start_dir,
            QFileDialog.Option.ShowDirsOnly
        )
        if directory:  # Пользователь не нажал "Отмена"
            self.inputPath.setText(directory)
    def checkboxSaveToProjectFolderClicked(self, checked):
        if not checked: # do not save to different folder inside the path
            self.checkboxSaveToProjectFolderIsChecked = False
            self.checkboxSaveToProjectFolder.setText("Okay, all photos will be right in the path.")
        else:
            self.checkboxSaveToProjectFolderIsChecked = True
            self.checkboxSaveToProjectFolder.setText("Photos will be saved to the subfolder inside the path.") # todo мб в переменную вынести
    def checkIfWorkerIsSet(self):
        if self.worker is None:
            self.writeToLog("Need to start the program.")
            return True
    def getAllDataFromUI(self):
        # Grabbing data from UI
        projectName = self.inputName.text()
        inputPath = self.inputPath.text()
        calculatedPath = self.path
        doSaveToProjectFolder = self.checkboxSaveToProjectFolder.isChecked()
        return {
            "projectName": projectName,
            "inputPath": inputPath,
            "calculatedPath": calculatedPath,
            "doSaveToProjectFolder": doSaveToProjectFolder
        }
    def __startRegistering(self):
        self.buttonStart.setChecked(True)

        data = self.getAllDataFromUI()

        # Передаём управление внешней функции
        self.worker = Worker(data)
        self.worker.log.connect(self.writeToLog)
        self.worker.start()

    def __undoLastPhoto(self):
        if self.checkIfWorkerIsSet(): return
        self.worker.undoLastPhoto()

    def __previewLastPhoto(self):
        if self.checkIfWorkerIsSet(): return
        self.worker.previewLastPhoto()

    def __stopRegistering(self):
        if self.checkIfWorkerIsSet(): return

        self.buttonStart.setChecked(False)
        self.worker.stopRegistering()
        self.worker = None

    def __buttonRevealFolder(self):
        data = self.getAllDataFromUI()
        path = correctPath(data)

        answer = revealFolder(path)
        if answer:
            self.writeToLog(answer)

class Worker(QThread):
    log = pyqtSignal(str)

    def __init__(self, data):
        super().__init__()
        self.data = data
        self.running = False
        self.currentImage = None
        self.lastImage = None

    def run(self): # QThread, запускается с помощью start()
        self.startRegistering()

    def tryToGrabAnImage(self, name, path, attempts=8, timeToSleep=0.5) -> bool | None:
        for self.imageIteration in range(attempts):
            image = ImageGrab.grabclipboard()
            if isinstance(image, Image.Image):
                self.log.emit(f"Saving {name}.png...")
                imageFullPath = f'{path}/{name}.png'
                image.save(imageFullPath)
                self.currentImageFullPath = imageFullPath # для отката
                self.lastImage = image
                return True
            else:
                self.log.emit(f"{self.imageIteration+1}: Can't find an image.")
                sleep(timeToSleep)
                continue

    def checkIfFolderAlreadyExists(self):
        if not os.path.exists(self.path):
            self.log.emit(f"Creating folders in the path: {self.path}")
            os.makedirs(self.path, exist_ok=True)
    def startRegistering(self) -> None:
        data = self.data # dictionary

        projectName = parseProjectName(data["projectName"]) 
        self.path = correctPath(data) # todo: make this more readable
        self.checkIfFolderAlreadyExists()
        
        
        self.log.emit(f"First photo will be named as {projectName}-1.png") # math4-1.png
        self.running = True # for the ability to stop

        counter = 0
        self.log.emit("- Press Win+Shift+S to start!")
        while self.running:
            counter += 1
            waitForKeyPress(["win", "shift", "s"]) # todo: make settable
            if not self.running: break # не даст продолжить работать функции еще 1 раз после нажатия Stop
            waitForMousePress()
            self.log.emit("Click registered.")

            sleep(0.5)
            self.tryToGrabAnImage(f"{projectName}-{counter}", self.path)
            self.log.emit("Waiting for a new photo...")

    def __getPreviousExistingImagePath(self):
        imageIteratorFromThePath = self.imageIteration #todo: мб итератором self.imageIteration
        previousImageIteratorFromThePath = imageIteratorFromThePath - 1 # to not go below 1
        if previousImageIteratorFromThePath < 1:
            return None # обнуляет self.currentImageFullPath
        previousImagePath = re.sub(f"{imageIteratorFromThePath}.png", f"{previousImageIteratorFromThePath}.png", self.path)
        return previousImagePath

    def undoLastPhoto(self):
        if not hasattr(self, "currentImageFullPath") or self.currentImageFullPath is None:
            self.log.emit("No previous photo found.")
            return

        if not os.path.exists(self.currentImageFullPath): # * i don't know in what cases it will happen
            self.log.emit(f"{repr(self.currentImageFullPath)} does not exists.")
            return

        os.remove(self.currentImageFullPath) # absolute path to img C:\Users\Photos/test/test-1.png
        self.log.emit(f"Deleted {Path(self.currentImageFullPath).stem}.")
        self.currentImageFullPath = self.__getPreviousExistingImagePath()
        self.imageIteration -= 1  # decrement by 1
        
    def previewLastPhoto(self):
        if self.lastImage is not None:
            self.lastImage.show()
        else: self.log.emit("No image has been taken")        

    def stopRegistering(self):
        self.running = False
        self.log.emit("<<<< Stopped. <<<<")



def startQtApplication():
    app = QApplication([])
    window = MainWindow()

    window.show()
    app.exec()


if __name__ == "__main__":
    startQtApplication()