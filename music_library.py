import json

music_library = []

def load_library():
    global music_library

    try:
        with open("music_library.json", "r") as file:
            music_library = json.load(file)

    except FileNotFoundError:
        music_library = []

def save_library():
    with open("music_library.json", "w") as file:
        json.dump(music_library, file, indent=4)

def add_song():
    
    title = input("Enter song title: ")
    artist = input("Enter artist name: ")
    genre = input("Enter genre: ")

    song = {
        "title": title,
        "artist": artist,
        "genre": genre
    }

    music_library.append(song)
    save_library()


def view_songs():
    print("\n🎵 Music Library")

    if not music_library:
        print("Your library is empty.")
        return

    for song in music_library:
        print(f"{song['title']} - {song['artist']} ({song['genre']})")


def search_songs():
    search_term = input("Enter artist or song title to search: ").lower()

    found = False

    for song in music_library:
        if search_term in song["title"].lower() or search_term in song["artist"].lower():
            print(f"{song['title']} - {song['artist']} ({song['genre']})")
            found = True

    if not found:
            print("No songs found.")

def delete_song():
    title_to_delete = input("Enter song title to delete: ").lower()

    for song in music_library:
        if song["title"].lower() == title_to_delete:
            music_library.remove(song)
            save_library()
            print("Song deleted successfully!")
            return

    print("Song not found.")

def update_song():
    old_title = input("Enter song title to update: ").lower()

    for song in music_library:
        if song["title"].lower() == old_title:
            song["title"] = input("Enter new song title: ")
            song["artist"] = input("Enter new artist name: ")
            song["genre"] = input("Enter new genre: ")

            save_library()
            print("Song updated successfully!")
            return

    print("Song not found.")

load_library()

running = True

while running:
    print("\n🎵 Music Library Manager")
    print("1. Add Song")
    print("2. View Songs")
    print("3. Search Songs")
    print("4. Delete Song")
    print("5. Update Song")
    print("6. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_song()

    elif choice == "2":
        view_songs()

    elif choice == "3":
        search_songs()

    elif choice == "4":
        delete_song()

    elif choice == "5":
        update_song()

    elif choice == "6":
        print("Goodbye.")
        running = False