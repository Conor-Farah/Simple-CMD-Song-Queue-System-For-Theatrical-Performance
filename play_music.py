import pygame

# List of MP3 files (replace these placeholders with your actual files)
mp3_files = [
    "AnAmericanPrayer.mp3",
    "OldManTook.mp3",
    "DanzaDeLa.mp3",
    "RidersOnTheStorm.mp3",
    "MaggotBrain.mp3",
    "MaggotBrain1.mp3"
]

# Initialize pygame mixer
pygame.mixer.init()

print("Press ENTER to start playing the first track.")

for mp3 in mp3_files:
    input("Press ENTER to play the next track...")

    # Load and play the MP3 file
    pygame.mixer.music.load(mp3)
    pygame.mixer.music.play()

    print(f"Now playing: {mp3}")

    # Wait for user input to stop the song
    input("Press ENTER to stop playback and queue the next track...")
    pygame.mixer.music.stop()

print("All tracks finished playing.")