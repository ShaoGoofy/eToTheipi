# eToTheipi
A GUI wrapper for Linux that turns ydotool into an autoclicker



<img width="128" height="128" alt="e^ipiclickericon" src="https://github.com/user-attachments/assets/d0468178-6fa8-4bb5-b77a-9b6e5a8cfabc" />

!!! You will need to have YDoTool installed and have the daemon running
-----------------------------


eToTheipi is a GUI wrapper that essentially turns ydotool into an extremely simple autoclicker, with an intuitive ui. The autoclicker script itself is available too. It may not be the best, but you can always modify it on your copy. I know, you own your copy. Shocker.

Why use this instead of anything else? That's because there is no "anything else". The Wayland autoclickers I found myself worked only by simulating a remote desktop session. And I am not leaving a remote desktop session running when I want to occasionally turn on an autoclicker. This one doesn't bug you with the Lil "do you want to share your screen" prompt. Once you set it up, it's done. Works really similarly to OP autoclicker on Windows, but it can only click. Unless you edit the file to do it. Check the screenshot at the end.

AI has been used for this project, but it was mostly for the basic version of the .sh file and for the simple definitions which I didn't know how to write. All other use of AI was to educate myself on what tool I could use and how.
You will have to make your own .desktop file for the GUI, but the .sh file works anywhere on its own as long as you can assign a keybind to it.


i dont actually know if anyone else made something like this. if i stole someones idea, i didnt know it existed.

# Prerequisites
Python (for the GUI)

Ydotool

Bash (its usually preinstalled)

# Installation
(assuming the prerequisites are already installed and set up)

Just download the full repo (without README.md) and put it somewhere. Anywhere should be fine. If you don't know where, just put it in Documents or Home. Or git clone the repository.

Move everything to a single folder and allow all the scripts to execute by using chmod +x /path/to/script.(sh/py).

Make a desktop file for the python file, make sure to set exec as "python3 '/path/to/python.py'" (without double quotes and with the single quotes if the path contains spaces.
Set a keybind for the bash (.sh) file in your desktop environment. It's a toggle, meaning every time you execute the command, it toggles the autoclicker on and off.


# Features that will be added soon* 
-Macro recorder, editor and the macro itself

-Anti-detection (cps randomizer with adjustible field)


<img width="470" height="372" alt="image" src="https://github.com/user-attachments/assets/804d25a5-dae2-4729-a3f3-d56a5f1f3579" />


No, the keys section currently does nothing. Mad? Well code it yourself. I'm not doing it yet.
Also, the autoclicker can break online cps tests. its too fast. I don't remember clearly but this can easily go into the hundreds and maybe thousands of cps. Don't thank me, thank the creator of ydotool.

Even with Chatgpt, this project has been a learning experience for me. If you want to learn python, the way I do it is i ask AI to read the code to me and explain step by step what each part does and how.

PS: you can edit the values of the variables and they go back to normal once you set them using the PYUI

*never or in ~6 months
