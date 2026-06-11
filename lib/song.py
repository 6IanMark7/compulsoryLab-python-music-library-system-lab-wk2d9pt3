#!/usr/bin/env python3

class Song:
#CLASS ATTRIBUTES
    count=0
    genres={}
    artists={}
    genre_count={}
    artist_count={}

    def __init__(self, name, artist, genre):
        self.name=name
        self.artist=artist
        self.genre=genre
        Song.count+=1

    @classmethod
    def add_song_to_count(cls,song):
        if song:
            cls.count+=1
        pass
    @classmethod
    def add_to_genres(cls):
        pass
    @classmethod
    def add_to_artists(cls):
        pass
    @classmethod
    def add_to_genre_count(cls):
        pass
    @classmethod
    def add_to_artists_count(cls):
        pass

print(Song.count)
song1=Song("name1", "artist1", "genre1")
print(Song.count)

Song.add_song_to_count("song2")
print(Song.count)


    
