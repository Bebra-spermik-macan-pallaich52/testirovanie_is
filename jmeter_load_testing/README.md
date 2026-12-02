# Нагрузочное тестирование API в JMeter

## Варианты

| Вариант | Сценарий |
|---|---|
| v1 | Вход, сценарии Admin и Employee, очистка созданных записей |
| v2 | Сценарии v1 и проверка текущего пользователя через `GET /Auth/me` |
| v3 | Сценарии v1, подсчёт сотрудников и чтение мероприятия по ID |
| v4 | Сценарии v1, чтение профиля, созданного отдела, мероприятия и регистрации |

В каждом варианте `users.csv` содержит две учебные учётные записи, а `events.csv` — ID мероприятий. В исходных данных Employee уже записан на мероприятие № 1, поэтому оно исключено из CSV. JMeter получает роль, ID сотрудника и JWT из ответа на вход. Условные контроллеры запускают запросы для соответствующей роли. Созданные отделы и регистрации удаляются в конце сценария.

## Запуск в Windows

Установите Java, JMeter 5.6.3 и ASP.NET Core Runtime 7. Запустите API из корня репозитория в первом окне PowerShell.

```powershell
cd .\positions_api\v1\net7.0
.\WebAPI.exe --urls http://localhost:5000
```

Во втором окне перейдите из корня репозитория в папку выбранного варианта. Команды ниже предполагают, что папка `bin` JMeter добавлена в `PATH`.

```powershell
cd .\jmeter_load_testing\v1
jmeter -n -t load_test.jmx -l results.jtl -e -o html_report '-Jjmeter.reportgenerator.apdex_satisfied_threshold=500' '-Jjmeter.reportgenerator.apdex_tolerated_threshold=1500'
```

По умолчанию запускается 50 потоков, разгон 10 секунд, по 10 итераций. Отчёт открывается в `html_report/index.html`. Для следующего запуска задайте новые имена JTL-файла и папки отчёта. Для отладки используйте `-Jthreads=3 -Jramp=3 -Jloops=1`.

### Неверный пароль

```powershell
jmeter -n -t load_test.jmx -l bad_password.jtl -Jusers=users_invalid.csv -Jthreads=1 -Jramp=1 -Jloops=1
```

Ожидаемый результат контрольного прогона — один неуспешный запрос `POST /Auth/login` с кодом `401`. После него ролевые ветки пропускаются.

### Стресс-тест

```powershell
jmeter -n -t load_test.jmx -l stress_200.jtl -e -o stress_200_report -Jthreads=200 -Jramp=1 -Jloops=10 '-Jjmeter.reportgenerator.apdex_satisfied_threshold=500' '-Jjmeter.reportgenerator.apdex_tolerated_threshold=1500'
```

Для сравнения используйте значения `50`, `100`, `150` и `200` для `-Jthreads`. Перед сменой профиля перезапустите локальный API, чтобы восстановить исходные данные.

## Результаты

В каждом варианте `results.md` содержит метрики реальных прогонов, а `reports.zip` содержит JTL-файлы всех профилей и готовые HTML-отчёты для основного прогона и стресс-теста на 200 потоков. Чтобы восстановить HTML для другого профиля, распакуйте архив и выполните `jmeter -g stress_100/results.jtl -o stress_100_report` с теми же порогами APDEX.
