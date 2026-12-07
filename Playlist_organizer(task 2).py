#Task 2 - Playlist Organizer
import json
import random
import os

FILE = "playlist.json"


def load():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            print("Could not read saved playlist; starting fresh.")
    return []


def save(songs):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(songs, f, indent=2)


def show(songs):
    if not songs:
        print("Playlist is empty.")
        return
    for i, s in enumerate(songs, 1):
        print(f"{i}. {s}")


def longest_title(songs):
    return max(songs, key=len) if songs else None


def main():
    songs = load()
    menu = """
/// SOUNDSPACE ///
1 Add song     2 Remove song   3 Shuffle
4 Sort A-Z     5 Longest title 6 Show playlist
7 Quit
"""
    while True:
        print(menu)
        choice = input("Choice: ").strip()
        if choice == "1":
            title = input("Song title: ").strip()
            if not title:
                print("Title can't be empty.")
            elif title.lower() in (s.lower() for s in songs):
                print("Already in the playlist.")
            else:
                songs.append(title)
                print(f"Added '{title}'.")
        elif choice == "2":
            title = input("Song to remove: ").strip().lower()
            match = next((s for s in songs if s.lower() == title), None)
            if match:
                songs.remove(match)
                print(f"Removed '{match}'.")
            else:
                print("Song not found.")
        elif choice == "3":
            random.shuffle(songs)
            print("Shuffled!")
            show(songs)
        elif choice == "4":
            songs.sort(key=str.lower)
            print("Sorted alphabetically.")
            show(songs)
        elif choice == "5":
            longest = longest_title(songs)
            print(f"Longest title: {longest} ({len(longest)} characters)"
                  if longest else "Playlist is empty.")
        elif choice == "6":
            show(songs)
        elif choice == "7":
            save(songs)
            print("Playlist saved. Bye!")
            break
        else:
            print("Invalid choice.")
        save(songs)


if __name__ == "__main__":
    main()
