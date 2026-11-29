# Домашнее задание 8

class FileManager:
    def __init__(self, filename):
        self.filename = filename
        self.file = None

    def write(self, text):
        self.file.write(text)

    def __enter__(self):
        self.file = open(self.filename, 'w', encoding='utf-8')
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.file.close()

with FileManager('test.txt') as fm:
    fm.write('\nКогда говорят «механика двигателя»,'
             '\nобычно имеют в виду устройство и принцип'
             ' \nработы двигателя внутреннего сгорания (ДВС)')