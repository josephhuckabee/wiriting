try:# This opens example file for writing
    file = open('diaries.txt', 'w')
    file.write('Dear Diary,\nThis is a test diary entry.\nDear Diary,\nThis is a test diary entry.\nDear Diary,\nThis is a test diary entry.\nDear Diary,\nThis is a test diary entry.\nDear Diary,\nThis is a test diary entry.\n')
finally:
    file.close()

try:
    liked_songs = [
        {"Britney Spears": "Toxic"},
        {"Xtina Aguilera": "Genie in a Bottle"},
        {"Pink": "Jagged little pill"},
        {"Janet Jackson": "Party"},
        {"Destinys Child": "Soilder"},
        {"Spice Girls": "Spice up your Life"},
        {"Missy Elltio": "Work It"},
]

    fave_song_playlist = open('fave_song_playlist.txt', 'w')
    fave_song_playlist.write(str(liked_songs))
    fave_song_playlist.close()
    print(str(liked_songs))
finally:
    fave_song_playlist.close()

try:
    sent_message = 'Hey! Here is a secret message'
    with open('sent_message.txt', 'w') as file:
        file.write(sent_message)

    with open('sent_message.txt', 'r+') as file:
        #read the sent messahe form the file 
        original_message = file.read()

        #move cursor to beginning of file 
        file.seek(0)

        #delete the original message
        file.truncate(0)

        #write the new message
        new_message = original_message + ' - This message was sent at 10:00 AM'
        with open('sent_message.txt', 'w') as file:
            file.write(new_message)

finally:
    sent_message.close()
