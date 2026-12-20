class Kayit:
    def __init__(self, id=None):
        self._id = id

    @property
    def id(self):
        return self._id

    def tablo_satiri(self):
        return (self._id,)

    def __str__(self):
        return f"Kayit No: {self._id}"
