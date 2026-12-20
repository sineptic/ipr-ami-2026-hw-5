Я сделал задание на 10 баллов.

## 4. Готовый инструмент на localhost

В `inputSchema` у `ping` нет обязательных полей, поэтому передал `{}`.

![Четыре запроса curl, пустой ответ 202 и pong](screenshots/ping.jpg)

## 6. Поиск аудитории на localhost

[Код поиска](starter/tools.py) · `orbit` → Б-204 · `ORBIT` → Клуб не найден

![Тесты, список инструментов и оба вызова](screenshots/lookup.jpg)

## 8. Контейнер на ВМ

[Dockerfile](starter/Dockerfile) на локальной ВМ Colima

```sh
docker build -t clubs .
docker run -d --name clubs -p 127.0.0.1:8000:8000 clubs
docker ps
```

![docker ps, tools/list и поиск orbit](screenshots/docker.jpg)

## 10. Вопрос ассистенту

Подключил Pi к `http://127.0.0.1:18000/mcp` через SSH-туннель на порт 8000 ВМ.

![Вопрос, вызов lookup_club_room и ответ Pi](screenshots/pi.jpg)
