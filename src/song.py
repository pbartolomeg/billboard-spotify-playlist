class Song:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist

    def __repr__(self):
        return f"Song(title='{self.title}', artist='{self.artist}')"

