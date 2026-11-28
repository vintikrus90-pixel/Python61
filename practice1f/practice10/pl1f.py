import re

# practice 1
text = "Сегодня я узнал много нового о #Python и #регулярных выражениях. #Программирование — это круто!"
result = re.findall(r'#\w+', text)
print(f"Все найденные хэштеги: {result}")

# practice 2
text = "Серверы доступны по адресам: 192.168.1.1, 256.256.256.256, 127.0.0.1, 0.0.0.0, 300.300.300.300."
result = re.findall(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', text)
print(f"Все найденные ip-адреса: {result}")

valid_ips = []

for ip in result:
    valid = True
    for seg in ip.split('.'):
        if not (0 <= int(seg) <= 255):
            valid = False
            break
    if valid:
        valid_ips.append(ip)

print(f"Все найденные валидные ip-адреса: {valid_ips}")


# practice 3
text = "Пишите на support@example.com или sales@test.org. Спам: no-reply@spam.site"

result = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)

print(f"Все найденные email: {result}")

