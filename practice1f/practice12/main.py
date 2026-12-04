from abc import ABC


class DataManager(ABC):
    def save(self, data):
        pass

    def load(self):
        pass


class DatabaseDataManager(DataManager):
    def __init__(self):
        self.data = None

    def save(self, data):
        self.data = data

    def load(self):
        return self.data


class FileDataManager(DataManager):
    def save(self, data):
        with open('data.txt', 'w') as file:
            file.write(data)

    def load(self):
        with open('data.txt', 'r') as file:
            return file.read()


ddm = DatabaseDataManager()
ddm.save("какой нибудь текст")
print(ddm.load())

fdm = FileDataManager()
fdm.save("какой нибудь текст")
print(fdm.load())
