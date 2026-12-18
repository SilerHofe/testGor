# ЛР10
Пример собственного приложения вместо ссылки из методички (она дана как пример). Локально `python3 -m unittest discover -v`. Создать пустой репозиторий GitHub, затем в этой папке:
```
git init -b main
git add .
git commit -m 'Add application and CI tests'
git remote add origin https://github.com/USERNAME/REPOSITORY.git
git push -u origin main
```
Заменить USERNAME/REPOSITORY. Авторизоваться через GitHub CLI или токен (не хранить токен в файлах). На GitHub открыть Actions → run_tests → tests, убедиться, что тесты и coverage прошли. Сделать ещё один коммит и push, показать новый запуск. Скриншоты Actions и логов. Workflow находится в скрытой папке .github/workflows/test.yml. Локально четыре теста прошли; удалённый запуск не выполнялся.
