import re

text = "Мой номер телефона: +7 (123) 456-78-90. Также можно связаться по номеру +7 (987) 654-32-10."

pattern = r'\+\d{1,3}\s?\(\d{3}\)\s?\d{3}-\d{2}-\d{2}'

phone_numbers = re.findall(pattern, text)

print(phone_numbers)


import re


text = "Это тестовый текст, в котором есть повторяющиеся слова слова."


pattern = r'\b(\w+)\s+\1\b'


duplicates = re.findall(pattern, text)


print(duplicates)
