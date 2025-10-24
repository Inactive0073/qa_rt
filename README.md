# Автоматизированное тестирование Dog API
Курс/зачёт: Автоматизированное тестирование  
Тестируемый сервис: https://dog.ceo/dog-api/  
Автор: Юманов Алексей (репозиторий rt_qa)  

## Цель работы
Разработать набор автоматизированных тестов для Dog API, покрывающих ключевые сценарии:
- получение случайного изображения собаки;
- получение списка пород;
- получение случайного изображения по породе;
- поведение при неверном запросе (ошибка / 404).

Требование: тестировать только API. Архитектура клиента — fluent (методы возвращают self) для удобного цепочного стиля в тестах.

## Что в репозитории
- src/models/dog_api.py — fluent-клиент для Dog API (запросы + удобные проверки should_*).
- src/test/test_dog_api.py — pytest-тесты, использующие клиент.
- src/test/conftest.py — фикстура `client()` для централизованного создания DogApiClient.
- pytest.ini / requirements.txt — конфигурация и зависимости (если есть).

## Краткая архитектура тестов
- Каждый тест использует fixture `client()` (scope: function по умолчанию).
- Клиент выполняет HTTP-запрос и хранит last_response / last_json.
- В тестах сначала вызываем запрос и цепочку проверок:
  client.random_image().should_be_success().should_have_message_url()
  затем безопасно читаем payload: data = client.json()
- Свойства last_response/last_json бросают явное исключение, если запрос не выполнялся — fail-fast поведение.

## Покрываемые сценарии (тест-кейсы)
1. test_random_image_success_chain  
   - GET /breeds/image/random  
   - Ожидается status == "success", message — URL изображения (jpg/png).
2. test_breed_list_and_boxer_image  
   - GET /breeds/list/all -> содержится "boxer"  
   - GET /breed/boxer/images/random -> status success и в URL есть "/boxer/".
3. test_invalid_breed_returns_error  
   - GET /breed/invalid_breed/images/random -> ожидание error / 404 и понятного сообщения.

## Установка (Windows)
Открыть PowerShell / cmd / Git Bash в корне репозитория:
````bash
python -m pip install --upgrade pip
python -m venv .venv
source .venv/Scripts/activate || .venv/Scripts/activate
python -m pip install -r requirements.txt
# если requirements.txt нет, то:
python -m pip install pytest requests