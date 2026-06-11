#!/usr/bin/env python3

class Song:
#CLASS ATTRIBUTES
    count=0
    genres={}
    artists={}
    genre_count={}
    artist_count={}

    def __init__(self, name, artist, genre):
    #INITIALIZING INSTANCE ATTRIBUTES
        self.name=name
        self.artist=artist
        self.genre=genre

    #INITIALIZING CLASS ATTRIBUTES
        Song.count+=1
        Song.genres[self.genre]=self.genre
        Song.artists[self.artist]=self.artist

        Song.genre_count[self.genre] = Song.genre_count.get(self.genre, 0) + 1
        Song.artist_count[self.artist]=Song.artist_count.get(self.artist, 0) +1


#CLASS METHODS [ add_song_to_count, add_to_genres, add_to_artists, add_to_genre_count, add_to_artists_count ]
    @classmethod
    def add_song_to_count(cls,song):
        if song:
            cls.count+=1
    
    @classmethod
    def add_to_genres(cls, genre):
        try:
        #APPEND EACH ARTIST TO ARTISTS OBJECT
            if genre not in cls.artists:
                cls.genres[genre]=genre
        except:
            raise ValueError("Genre already exists")
        
    @classmethod
    def add_to_artists(cls, artist):
        try:
        #APPEND EACH ARTIST TO ARTISTS OBJECT
            if artist not in cls.artists:
                cls.artists[artist]=artist
                
        except:
            print("Artist already exists")
    
    @classmethod
    def add_to_genre_count(cls, genre):
        if genre in cls.genre_count:
            cls.genre_count[genre]+=1
        else:
             cls.genre_count[genre]=1

    @classmethod
    def add_to_artists_count(cls, artist):
        if artist in cls.artist_count:
            cls.artist_count[artist]+=1
        else:
             cls.artist_count[artist]=1

# print(Song.count)
# song1=Song("name1", "artist1", "genre1")
# print(Song.count)

# Song.add_song_to_count("song2")
# print(Song.count)

# #ARTISTS
# # Song.add_to_artists("artist2")
# song2=Song("name2", "artist2", "genre2")
# Song.add_to_artists("artist3")
# print(Song.artists)

    
