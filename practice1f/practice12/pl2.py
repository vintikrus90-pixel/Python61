from abc import ABC, abstractmethod


class DataManager(ABC):
    @abstractmethod
    def save(self, data):
        pass

    @abstractmethod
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
        with open('data.txt', 'w', encoding='utf-8') as file:
            file.write(data)

    def load(self):
        with open('data.txt', 'r', encoding='utf-8') as file:
            return file.read()


ddm = DatabaseDataManager()
ddm.save("какой нибудь «Люди в чёрном 3» (2012) — это третья часть  текст в бд")
print(ddm.load())

fdm = FileDataManager()
fdm.save("какой нибудь текст в файле")
print(fdm.load())
