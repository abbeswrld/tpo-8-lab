# Лабораторная работа №8. Основы автоматизации тестирования

Данный проект содержит 10 автотестов для сайта SauceDemo (https://www.saucedemo.com/).

## Требования
- Python 3.10+
- Установленные зависимости из `requirements.txt`

## Установка и запуск
1. Клонировать репозиторий.
2. Установить зависимости: `pip install -r requirements.txt`
3. Запустить тесты: `pytest tests/ --alluredir=allure-results`
4. Сгенерировать Allure-отчет: `allure serve allure-results`
