# **Приложение 1\. Детализация описания API**


## **Обзор**

Данное приложение описывает API модуля управления финансовыми операциями в системе ADSPIRIN. Он охватывает создание заявок на вывод средств, получение истории выводов и транзакций, а также запрос лимитов на вывод и текущих курсов монет в системе.  
Базовый URL: [https://dev.adspirin.net](https://dev.adspirin.net)

## **Эндпоинты**

### **Данные о клиенте**

Endpoint: **POST /api/get-client**  
Описание: Получение информации о балансе пользователя и текущем уровне.  
Параметры:

| "chat\_id": "751943014" |
| :---- |

Ответ:

| {  "success": true,  "message": "OK",  "data": {    "balance": 12,    "frozen\_balance": 0,    "level": {      "name": "second level",      "description": "second level description",      "picture": "https://personal-cabinet.adspirin.net/levels/1746954456\_1048065\_1.jpeg",      "min\_amount\_coins\_earned": 2,      "max\_amount\_coins\_earned": 4,      "current\_coins\_earned": 3.5    }  }} |
| :---- |

## **Изменение данных клиента**

Endpoint: **POST /api/edit-client-information**  
Описание: Обновление информации о пользователе.

## **Активные задачи**

Endpoint: **POST /api/get-tasks**  
Описание: Получение списка доступных заданий.  
Заголовки:

| X-Telegram-Data: 1X-Telegram-Hash: 2 |
| :---- |

Параметры:

| {  "chat\_id": "938341087",  "sort": "old"  // new, old, started, unstarted} |
| :---- |

Ответ:

| {  "success": true,  "message": "OK",  "data": {    "tasks": \[      {        "id": 1250,        "campaign\_id": 123,        "completed": 0,        "reward\_is\_claimed": 0,        "name": "Первое составное задание\!",        "created\_at": "11-09-2025 18:08:46",        "expired\_at": 1757862526,        "completed\_at": null,        "subtasks": \[          {            "id": 3504,            "task\_id": 1250,            "uid": "1170a4e2-918a-4d1c-946f-3fc684a421c8",            "token": "599fc8f9-ef92-4c73-9f35",            "name": "Какой минимальный вывод?",            "type": "text",            "content": "Текст задания...",            "link": null,            "link\_title": null,            "link\_description": null,            "link\_preview": null,            "quiz": \[              {                "question": "Какая минимальная сумма для вывода?",                "answers": \[                  {                    "text": "$100",                    "correct": false                  },                  {                    "text": "$1",                    "correct": true                  }                \]              }            \],            "completed": 0,            "quiz\_completed": 0,            "completed\_at": null,            "reward": 50,            "reward\_is\_claimed": 0,            "moderation": 0          }        \]      }    \],    "tasks\_count": 8,    "simple\_tasks": \[      {        "id": 6795,        "uid": "bb311a2a-588f-4155-9d24-eb7b5b24b3d1",        "token": "c78d0e32-f7e1-4ced-b854",        "name": "Сразись в Squid Fighter",        "type": "webhook",        "description": "Оплачиваются новые игроки сыгравшие не менее одной игры",        "link": "https://t.me/squidfighter\_bot?start=Utir8hsH\_c0pc78d0e32-f7e1-4ced-b854",        "completed": 0,        "completed\_at": null,        "quiz\_completed": 1,        "reward\_is\_claimed": 0,        "reward": 100,        "moderation": 0      }    \],    "simple\_tasks\_count": 24,    "percentage\_scroll\_size": 80,    "percentage\_views\_video": 50  }} |
| :---- |

## **Завершенные задачи**

Endpoint: **POST /api/get-completed-tasks**  
Описание: Получение списка выполненных заданий.  
Заголовки:

| X-Telegram-Data: 1X-Telegram-Hash: 2 |
| :---- |

Параметры:

| "chat\_id": "399969318" |
| :---- |

## **Уровни**

Endpoint: **POST /api/get-levels**  
Описание: Получение информации о системе уровней.  
Параметры:

| "chat\_id": "938341087","X-Telegram-Data": "1","X-Telegram-Hash": "2" |
| :---- |

### **Уведомления**

### **Получение уведомлений**

Endpoint: **POST /api/get-notifications**  
Параметры:

| chat\_id: "938341087",X-Telegram-Data: "1",X-Telegram-Hash: "2" |
| :---- |

## **Отметка уведомлений как прочитанных**

Endpoint: **POST /api/read-notifications**  
Параметры:

| chat\_id: "938341087",notificationId: "4"  // или "all" для всех уведомлений |
| :---- |

## **FAQ**

Endpoint: **POST /api/get-faqs**  
Параметры:

| chat\_id: "1828283377" |
| :---- |

## **Модерация**

Endpoint: **POST /api/mark-moderation**  
Описание: Отметка задания как прошедшего модерацию.  
Параметры:

| chat\_id: "938341087",token: "6c3620c136fe7875b4110ed259b313f72624373c221fccddd9f23bfc6dd7673f" |
| :---- |

## **Установка кошелька**

Endpoint: **POST /api/set-wallet**  
Описание: Привязка кошелька для вывода средств.  
Параметры:

| chat\_id: "938341087",type: "ton",  // ton, usdt\_trc20, bank\_cardwallet: "123" |
| :---- |

## **Верификация**

Endpoint: **POST /api/set-verification-photos**  
Описание: Загрузка документов для верификации.  
Параметры (form-data):

| chat\_id: "938341087"passport\_image: файл (изображение паспорта)selfie\_image: файл (селфи с паспортом) |
| :---- |

## **Подготовка данных**

Endpoint: **POST /api/prepare-data**  
Описание: Сбор данных о клиенте (без параметров).  
Параметры (form-data):

| chat\_id: "938341087" |
| :---- |

## **Вывод средств, лимиты и курс системы**

Формат: REST / JSON  
Базовый URL: [https://dev.adspirin.net](https://dev.adspirin.net)

## 

## **Эндроинты:**

## **Создание заявки на вывод**

Endpoint: **POST /api/create-withdrawal**  
Описание: Создание новой заявки на вывод средств через различные платежные системы.

* Заголовки:

| X-Telegram-Data: 1X-Telegram-Hash: 2 |
| :---- |

* Параметры:

| {  "chat\_id": "938341087",  "type": "ton",  // bank\_card, usdt\_trc20, ton  "amount": "2",  "account\_details": "адрес кошелька или номер банковской карты"} |
| :---- |

Ответ:

| {  "chat\_id": "938341087",  "type": "ton",  // bank\_card, usdt\_trc20, ton  "amount": "2",  "account\_details": "адрес кошелька или номер банковской карты"} |
| :---- |

## **История выводов**

Endpoint: **POST /api/get-my-withdrawals**  
Заголовки:

| X-Telegram-Data: 1X-Telegram-Hash: 2 |
| :---- |

Параметры:

| chat\_id: "938341087" |
| :---- |

Ответ:

|  { "success": true,  "message": "OK",  "data": \[\]} |
| :---- |

## **Курс системы**

Метод: POST  
URL: {{dev}}/api/get-coin-rates?=  
Описание: Возвращает актуальные курсы монет (внутренней валюты системы) по отношению к основным валютам. Используется для отображения пользователю или при расчётах стоимости вывода.

* Параметры тела запроса:

| chat\_id: "938341087" |
| :---- |

* Пример ответа (200 ОК):

| {    "success": true,    "message": "OK",    "data": {        "TON": 27310,        "USDT": 10000,        "USD": 10000    }} |
| :---- |

## **Лимиты для вывода**

Метод: POST  
URL: {{dev}}/api/get-client-withdrawal-settings  
Описание: Возвращает минимальные и максимальные лимиты вывода средств, установленные для клиента. Помогает валидировать запрос перед созданием заявки на вывод.

* Параметры тела запроса:

| chat\_id: "938341087" |
| :---- |

* Пример ответа (200 ОК):

| {    "success": true,    "message": "OK",    "data": \[        {            "withdrawal\_method": "ton",            "min": 1.0981,            "max": 366.0322,            "available": 0.3682        },        {            "withdrawal\_method": "usdt\_trc20",            "min": 3,            "max": 1000,            "available": 1.006        }    \]} |
| :---- |

## **История транзакций**

Метод: POST  
URL: {{dev}}/api/get-transaction-history  
Описание: Возвращает полную историю транзакций пользователя, включая начисления, списания, заморозки и вознаграждения. Используется для отображения движения средств в личном кабинете.

* Заголовки запроса:

| X-Telegram-Data: 1X-Telegram-Hash: 2 |
| :---- |

* Параметры тела запроса:

| chat\_id: "938341087" |
| :---- |

* Пример ответа (200 OK):

| {    "success": true,    "message": "OK",    "data": {        "transactions": \[            {                "amount": 100,                "type": "reward",                "status": "success",                "created\_at": "2025-04-08T06:26:15.000000Z",                "target": "balance"            },            {                "amount": 100,                "type": "reward",                "status": "success",                "created\_at": "2025-04-08T06:27:26.000000Z",                "target": "balance"            },            {                "amount": 16203,                "type": "reward",                "status": "success",                "created\_at": "2025-04-08T06:49:07.000000Z",                "target": "balance"            },            {                "amount": \-17903,                "type": "reward",                "status": "success",                "created\_at": "2025-04-08T14:43:45.000000Z",                "target": "balance"            },            {                "amount": 903,                "type": "reward",                "status": "success",                "created\_at": "2025-04-11T13:16:22.000000Z",                "target": "balance"            },            {                "amount": 2,                "type": "reward",                "status": "success",                "created\_at": "2025-04-15T12:52:18.000000Z",                "target": "balance"            },            {                "amount": 5,                "type": "reward",                "status": "success",                "created\_at": "2025-04-15T13:25:33.000000Z",                "target": "frozen"            },            {                "amount": \-1002,                "type": "reward",                "status": "success",                "created\_at": "2025-04-15T13:25:49.000000Z",                "target": "balance"            }        \]    }} |
| :---- |

