# pyScreenSaver

## What is this?

It's a little Python script and now even a Qt window application that allows you to screenshot and forget naming file after it. <br>
I made it to facilitate screenshotting my math answers where are like 12-17 pictures and each time I had to go to that picture, click "Save it", name it something like "math1_L1-1.png" and then close the window.

## Download

```
git clone https:///gitlab.pashahome.ru/portalpasha1337/pyscreensaver.git
cd pyscreensaver
python3 -m venv .venv

Linux: source .venv/Scripts/activate 
Windows: .\.venv\Scripts\activate
```

### Compile:
1. Make sure you have done **Download**'s code section
2. Run `pip install -r requirements.txt` to download all dependencies
2. Run `pyinstaller --onefile --windowed --name "pysaver" --icon=pysaver-img.ico qt.py`. <br>
That will compile the window application to the `dist/pysaver.exe` file.
3. Done!

## Starting up

### Window appliction
- Start `pysaver.exe` file from `dist/pysaver.exe`.

### CLI
1. Download cli dependencies: `pip install -r requirements-cli.txt`
1. Enter to your enviroment on **Linux**: <br>
    `source .venv/Scripts/activate` <br>
   On **Windows**: <br>
    `.\.venv\Scripts\activate`
2. Run main file with: <br>
    `python main.py`
3. Enter your project name.
4. Enter your path or leave it as your Pictures folder.
5. Now and so on you can press `Ctrl+Shift+S` and select desired region. Photo will be saved automatically at the given path.
6. Press `Ctrl+C` or close the window to stop the capture.

##### How it works in CLI:
1. App is waiting for `Ctrl+Shift+S` + `left click (release)` combination.
2. Waits some time to prevent capturing prevoius image.
3. Grabs an image from the clipboard
4. Saves it on a given path
5. Repeats whole process again


## Contribution
If you want to develop this little script write me a message at admin@pashahome.ru. Right now new GitLab accounts are forbidden to create here.


## In future:
1. Add listening some combination to exit the program. Right now you need to `Ctrl+C` or close current windows to exit.
2. ~~Add photo denying~~ (in ui)
3. ~~Umm, maybe some UI...~~
