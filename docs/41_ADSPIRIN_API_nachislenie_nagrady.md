# **ADSPIRIN API — Начисление награды**


Формат: REST / x-www-form-urlencoded  
Базовый URL: https://dev.adspirin.net

## **Обзор**

Данный документ описывает API модуля начисления наград в системе ADSPIRIN. Он охватывает получение вознаграждений за выполнение различных типов задач, завершение рекламных кампаний, просмотр рекламы и достижение уровней.

## **Эндпоинты**

## **Награда за завершение задачи в рекламной кампании**

Метод: POST  
URL: {{dev}}/system/claim-reward-from-campaign-task  
Описание: Начисляет награду пользователю за выполнение отдельной задачи в рамках рекламной кампании. API проверяет валидность токена и начисляет бонусы на баланс пользователя.

* Параметры тела запроса:

| chat\_id: тип: string, обязательный, Уникальный идентификатор пользователя Telegramtoken: тип: string, обязательный, Токен, подтверждающий выполнение задачи |
| :---- |

* Пример запроса:

| curl \-X POST "https://personal-cabinet.adspirin.net/system/claim-reward-from-campaign-task" \\  \-d "chat\_id=938341087" \\  \-d "token=bfba215e248fed00a65581e0015c2f97f2bda5284117a3aae52d4d7e439aea2a" |
| :---- |

* Пример ответа (200 OK):

| {  "success": true,  "message": "OK",  "data": {    "reward\_amount": 150,    "currency": "coins"  }} |
| :---- |

## **Получение награды за завершенную рекламную кампанию**

Метод: POST  
URL: {{dev}}/system/claim-reward-from-campaign  
Описание: Начисляет итоговую награду за полное завершение рекламной кампании.

* Параметры тела запроса:

| chat\_id: тип: string, обязательный, Уникальный идентификатор пользователя Telegramtoken: тип: string, обязательный, Токен, подтверждающий выполнение задачи |
| :---- |

* Пример запроса:

| curl \-X POST "https://personal-cabinet.adspirin.net/system/claim-reward-from-campaign" \\  \-d "chat\_id=1828283377" \\  \-d "task\_id=19" |
| :---- |

* Пример ответа (200 OK):

json

| {  "success": true,  "message": "OK",  "data": {    "campaign\_reward": 1000,    "currency": "coins",    "campaign\_name": "Название кампании"  }} |
| :---- |

## **Получить награду за просмотр рекламы**

Метод: POST  
URL: {{dev}}/system/claim-ads-reward  
Описание: Начисляет награду пользователю за просмотр рекламного материала.

* Параметры тела запроса:

| chat\_id: integer (Идентификатор пользователя Telegram) |
| :---- |

* Пример запроса: 

| curl \-X POST "https://personal-cabinet.adspirin.net/system/claim-ads-reward" \\ \-d "chat\_id=938341087" |
| :---- |

* Пример ответа (200 OK):

| {  "success": true,  "message": "OK",  "data": {    "ads\_reward": 50,    "currency": "coins",    "ads\_type": "video"  }} |
| :---- |

## **Получение награды за уровень**

Метод: POST  
URL: {{dev}}/api/claim-level-reward  
Описание: Начисляет награду за достижение определенного уровня в системе.

* Параметры тела запроса:

| chat\_id: integer (идентификатор чата пользователя)level\_id: 2 (идентификатор уровня) |
| :---- |

* Пример запроса

| curl \-X POST "https://personal-cabinet.adspirin.net/api/claim-level-reward" \\  \-d "chat\_id=938341087" \\  \-d "level\_id=2" |
| :---- |

* Пример ответа (200)

| {  "success": true,  "message": "OK",  "data": {    "level\_reward": 500,    "currency": "coins",    "level\_number": 2  }} |
| :---- |

## **Награда за завершение простой задачи**

Метод: POST  
URL: {{dev}}/system/claim-reward-from-simple-task  
Описание: Начисляет награду за выполнение простой (обычной) задачи в системе.

* Параметры тела запроса:

| chat\_id: 938341087 (идентификатор чата пользователя)token: fd8ccbdffd2ec15f2cff356b4bb2caf6319e5373b618ae1a702047d27949c13b (токен авторизации) |
| :---- |

* Пример запроса:

| curl \-X POST "https://personal-cabinet.adspirin.net/system/claim-ads-reward" \\  \-d "chat\_id=938341087" |
| :---- |

* Пример ответа (200 OK):

| {  "success": true,  "message": "OK",  "data": {    "task\_reward": 200,    "currency": "coins",    "task\_type": "simple"  }} |
| :---- |

## **Начисление награды за просмотр видео (извне)**

Метод: GET  
URL: {{dev}}/system/ads-reward?user\_id=938341087  
Описание: Внешний эндпоинт для начисления награды за просмотр видео-рекламы. Используется внешними системами для интеграции.

* Параметры запроса:

| user\_id: 938341087 (идентификатор пользователя) |
| :---- |

* Пример запроса:

| curl \-X GET "https://personal-cabinet.adspirin.net/system/ads-reward?user\_id=938341087" |
| :---- |

* Пример ответа (200 OK):

| {  "success": true,  "message": "Reward credited successfully",  "data": {    "user\_id": 938341087,    "reward\_amount": 50,    "currency": "coins"  }} |
| :---- |

