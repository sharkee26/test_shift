# Meeting Room Service

Сервис бронирования переговорных комнат для коворкинга

## Возможности:
+ Регистрация пользователей
+ Авторизация через JWT
+ Получение информации о текущем пользователе
+ Создание переговорных комнат
+ Создание временных слотов
+ Просмотр списка комнат
+ Просмотр списка слотов
+ Создание бронирований
+ Отмена бронирований
+ Разграничение прав доступа (employee/admin)

## Технологии:
+ Python 3.13+
+ FastAPI
+ SQLite
+ JWT
+ Poetry
+ Pytest
+ Docker
+ Docker Compose

## Запуск проекта через Poetry

Установка зависимостей:
```
poetry install
```

Запуск приложения:
```
poetry run uvicorn app.main:app
```

После запуска сервис будет доступен по адресу:
http://localhost:8000/docs

Состояние сервиса:
http://localhost:8000

## Запуск через Docker

Сборка образа:
```
docker build -t meeting-room-service . 
```

Запуск контейнера:
```
docker run -d -p 8000:8000 --name meeting-room-service meeting-room-service 
```

После запуска сервис будет доступен по адресу:
http://localhost:8000/docs 

## Запуск через Docker Compose

Запуск:
```
docker compose up --build 
```

После запуска сервис будет доступен по адресу:
http://localhost:8000/docs 

## Тестирование

Запуск тестов:
```
poetry run pytest 
```

## Примеры работы

Регистрация пользователя:

<img width="1431" height="333" alt="изображение" src="https://github.com/user-attachments/assets/35b20e1d-13f5-492a-9c31-a2ddfa1c1160" />
<img width="1427" height="153" alt="изображение" src="https://github.com/user-attachments/assets/8201a75a-18b7-4df4-bac4-63d97c259047" />


Авторизация:

<img width="646" height="587" alt="изображение" src="https://github.com/user-attachments/assets/cee86bf5-01c5-4d53-84ff-3860955ba380" />
<img width="649" height="434" alt="изображение" src="https://github.com/user-attachments/assets/98bdd4a2-1b61-4472-b27d-26b0eabff993" />


Получение JWT токена:

<img width="1426" height="410" alt="изображение" src="https://github.com/user-attachments/assets/d1e7fdaf-03e6-4792-9980-9257e9605561" />


Создание комнаты:

<img width="1428" height="315" alt="изображение" src="https://github.com/user-attachments/assets/1f6ede49-bd26-4f7f-bb75-64fc6f79a3c7" />
<img width="1431" height="152" alt="изображение" src="https://github.com/user-attachments/assets/a16005e1-a66c-4a97-b74c-39f76c9649fa" />


Создание временного слота:

<img width="1429" height="323" alt="изображение" src="https://github.com/user-attachments/assets/230ac7dd-fc28-4356-b874-e5d084d7f896" />
<img width="1434" height="156" alt="изображение" src="https://github.com/user-attachments/assets/8e7a537a-7bfb-4ee7-be08-5050e887dfe6" />


Создание бронирования:

<img width="1427" height="336" alt="изображение" src="https://github.com/user-attachments/assets/23a97bb6-ecfe-46ed-b288-76bb17956ced" />
<img width="1427" height="190" alt="изображение" src="https://github.com/user-attachments/assets/7e95af2c-cb9d-4376-8758-6f49fb1eac46" />


Просмотр бронирований:

<img width="1426" height="211" alt="изображение" src="https://github.com/user-attachments/assets/bb5c042f-c359-4470-bb91-d332dfa1c20f" />
<img width="1432" height="479" alt="изображение" src="https://github.com/user-attachments/assets/72e4f5b3-89a5-4339-b25b-dcb9177934c3" />


Отмена бронирования:

<img width="1429" height="223" alt="изображение" src="https://github.com/user-attachments/assets/8d35bdb5-4155-4db8-8252-bfcb3668b6b9" />
<img width="1435" height="148" alt="изображение" src="https://github.com/user-attachments/assets/db005408-7a88-4ca4-a901-755fc36b6514" />
