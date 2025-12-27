# Импортируем нужные библиотеки
import os
import requests
import json

# Перед запуском необходимо задать переменную окружения с API ключом VirusTotal.
api_key = os.environ.get('VirusTotal')

# Если ключ не найден, выводим ошибку и выходим
if not api_key:
    print("Ошибка: API-ключ не найден. Убедись, что переменная окружения 'VirusTotal' установлена.")
    exit()

# URL для запроса отчета о файле по его хешу (пример для API v3)
# Я взял для примера хеш тестового файла EICAR
file_hash = '275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f'
url = f'https://www.virustotal.com/api/v3/files/{file_hash}'

# Заголовки для авторизации. VirusTotal требует ключ в заголовке x-apikey
headers = {
    'x-apikey': api_key
}

print(f"Отправляю запрос для хеша: {file_hash}")

# Выполняем GET-запрос к API
try:
    response = requests.get(url, headers=headers)
    # Проверяем, что запрос прошел успешно (код 200)
    if response.status_code == 200:
        # Получаем JSON из ответа
        json_response = response.json()
        # Выводим JSON в консоль с красивым форматированием
        print("Результат сканирования")
        print(json.dumps(json_response, indent=4, ensure_ascii=False))
    else:
        # Если пришел другой код, выводим ошибку
        print(f"Ошибка! Сервер вернул код: {response.status_code}")
        print(f"Ответ сервера: {response.text}")

except requests.exceptions.RequestException as e:
    print(f"Произошла ошибка при подключении: {e}")
