# Образ для запуска автотестов Sprint_9.
FROM python:3.11-slim

WORKDIR /app

# Устанавливаем зависимости отдельно от кода — для кеширования слоёв.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем проект.
COPY . .

# По умолчанию запускаем тесты с генерацией результатов Allure.
CMD ["pytest", "--alluredir=allure-results"]
