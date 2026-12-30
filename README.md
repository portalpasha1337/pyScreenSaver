# pyScreenSaver

## What is this?

It's a little Python script and now even a Qt window application that allows you to screenshot and forget naming file after it. <br>
I made it to facilitate screenshotting my math answers where are like 12-17 pictures and each time I had to go to that picture, click "Save it", name it something like "math1_L1-1.png" and then close the window.

![UI image](https://pashahome.ru/pyScreenSaver-ui.png)

## Download
```
git clone https:///gitlab.pashahome.ru/portalpasha1337/pyScreenSaver.git
-> or just download the archive and unpack it
cd pyScreenSaver-main
```

### Build UI (for Windows):
1. Make sure you have done **Download**'s code section
2. Run `pip install -r requirements.txt` to download all dependencies
2. Run `pyinstaller --onefile --windowed --name "pysaver" --icon=pysaver-img.ico --add-data "pysaver-img.ico;." qt.py`. <br>
That will compile the window application to the `dist/pysaver.exe` file.
3. Done!

## Starting up

### UI appliction
- Start `pysaver.exe` file from `dist/pysaver.exe`.

### CLI
1. Create the python enviroment: `python3 -m venv .venv`
2. Enter to your enviroment on **Linux**: <br>
    `source .venv/Scripts/activate` <br>
   or on **Windows**: <br>
    `.\.venv\Scripts\activate`
3. Download cli dependencies: `pip install -r requirements-cli.txt`
4. Run main file with: <br>
    `python main.py`
5. Enter your project name.
6. Enter your path or leave it as your Pictures folder.
7. Now and so on you can press `Ctrl+Shift+S` and select desired photo region. Photo will be saved automatically at the given path.
8. Press `Ctrl+C` or close the window to stop the capture.

##### How it works in CLI:
1. App is waiting for `Ctrl+Shift+S` + `left click (release)` combination.
2. Waits some time to prevent capturing prevoius image.
3. Grabs an image from the clipboard
4. Saves it on a given path
5. Repeats whole process again


## Contribution
If you want to develop this little script then you can either go to the same repository on [GitHub](https://github.com/portalpasha1337/pyScreenSaver) or write me a message at admin@pashahome.ru because right now new GitLab accounts are forbidden to create here.


## In future:
1. Add listening some combination to exit the program. Right now you need to `Ctrl+C` or close current windows to exit.
2. ~~Add photo denying~~ (in ui)
3. ~~Umm, maybe some UI...~~ (commit #ede490)
4. ~~Allow to open file explorer when program isn't started~~ (commit #e5de4c)
5. ~~Add icon for a window itself~~ (commit #809049)
6. Warn if file already exists + add ignore flag
7. Do not start console when clicking Preview last photo in .exe file
8. Allow to open last photo when program isn't started
9. Make key combination customisible
10. Dark theme
11. Allow redefining iterator (to allow to start naming files, for example, from number 9 instead of 1)
