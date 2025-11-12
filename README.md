# PlaylistAnalyser

A simple tool written in python that analyses a (shared) playlist and calculates some statistics about it.

For every user in the playlist, it determines:
- The total length of songs added by the user
- The average length and variance of songs added by the user

Additionally, it creates some pictures of the running totals for the above two things.

## How to use this tool
### Preparations
This tool is written in [Python](https://www.python.org/), so you will have to install it. This depends on your operating system, but I recommend:
- (Windows): Using the [official installer](https://www.python.org/downloads/windows/)
- (MacOS): Using the wonderful [brew package manager](https://brew.sh/)
- (Linux): Using your distro's package manager, like apt. But I'll assume you know what you are doing if you're running Linux.

Additionally, you could use git to clone this repo, but you can also just download the source files.

### Downloading and installing
Open a terminal and change to your users root folder (if you're not already there):

'''
cd ~
'''

Then, clone this repo by using git:
'''
git clone https://github.com/jarndejong/SpotifyPlaylistAnalyzer.git
'''
If you don't have git just download the source files and put it in a folder called 'PlaylistAnalyser'

And change into the directory (you can use the 'tab' key to autocomplete):

'''
cd PlaylistAnalyser
'''

It is good practice to create a _virtual environment_ for Python, so that your installation doesn't interfere with other Python code on your system:

'''
python3 -m venv .venv
'''

Now install the required python packages through pip:
'''
.venv/bin/python -m pip install -r requirements.txt
'''

You're all set now!

### Setting up
You have to add your info and settings. Specifically, there are two files you need to adapt.
First, fill in your spotify credentials here:



## Online repository
The publicly available repository on GitHub (i.e. available [here](https://github.com/jarndejong/SpotifyPlaylistAnalyzer.git); most likely currently viewing this one) is an automated mirror from a private, self-hosted git repository.