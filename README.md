# SoundSpace: Playlist Organizer

A command-line Python tool to manage a playlist of songs. Add and remove
songs, shuffle the order, sort alphabetically and find the longest title. The
playlist is saved to a file, so it is still there the next time you run it.


## Features
- Add and remove songs (case-insensitive, duplicates blocked)
- Shuffle the playlist randomly
- Sort songs alphabetically
- Find the longest song title
- Saves to `playlist.json` after every change and loads it at startup
- Handles empty input and a missing or corrupted save file

## Reflection

**What I built:** A playlist manager that runs in the terminal. Songs are kept
in a list, and the menu lets the user add, remove, shuffle and sort them, show
the playlist and find the longest title. I added saving and loading with a JSON
file as the level-up, and gave the program its own SoundSpace menu style.

**What broke:** My playlist disappeared every time I closed the program,
because the list only lived in memory. I fixed this by saving it to
`playlist.json` after every change and loading it at startup. Sorting and
removing also treated "Song" and "song" as different titles, so I compared
lowercase versions to fix that.

**What I'd change:** I'd let users create and switch between several
playlists, and add song details such as artist and duration. I'd also add a
search option and tests for the functions.
