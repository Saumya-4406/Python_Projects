songs=["Believer","Perfect","Faded","Waves","Levitating","Obsessed","Stay","Calm down","Waves"]
print(songs)
import random
random.shuffle(songs)
print(songs)
R_list=[]
R_list.extend(songs[ -3 : ])
print("Recently played list: ",R_list)
print(list(set(songs)))
Backup_songs=songs.copy()
word=input("Enter the first letter of song: ")
for i in songs:
    if i[0]==word:
        print(i)
new_songs=[]
songs2=["Waves","Die with a smile"]
new_songs.append([Backup_songs,songs2])
print(new_songs)        
