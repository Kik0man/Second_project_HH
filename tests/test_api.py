import os
import sys
from typing import Any
from unittest.mock import Mock, patch

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

try:
    from api import HeadHunterAPI
except ImportError:
    # Если модуль в папке src
    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
    from src.api import HeadHunterAPI


class TestHeadHunterAPI:
    """Тесты для класса HeadHunterAPI"""

    def test_init(self) -> Any:
        """Тест инициализации API"""
        api = HeadHunterAPI()
        assert hasattr(api, "base_url")
        assert api.base_url == "https://api.hh.ru/vacancies"

    def test_init_without_params(self) -> Any:
        """Тест создания API без параметров"""
        api = HeadHunterAPI()
        assert isinstance(api, HeadHunterAPI)

    @patch("api.requests.get")
    def test_connect_success(self, mock_get: Any) -> Any:
        """Тест успешного подключения"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_get.return_value = mock_response

        api = HeadHunterAPI()

        # Проверяем, что метод выполняется без ошибок
        try:
            api.connect()
        except Exception as e:
            pytest.fail(f"connect() вызвал исключение: {e}")

    @patch("api.requests.get")
    def test_connect_with_error(self, mock_get: Any) -> Any:
        """Тест подключения с ошибкой"""
        mock_get.side_effect = Exception("Network error")

        api = HeadHunterAPI()

        # Проверяем, что метод выполняется без падения
        try:
            api.connect()
        except Exception as e:
            pytest.fail(f"connect() вызвал исключение: {e}")

    @patch("api.requests.get")
    def test_get_vacancies_success(self, mock_get: Any) -> Any:
        """Тест успешного получения вакансий"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "items": [
                {
                    "name": "Python Developer",
                    "alternate_url": "https://hh.ru/vacancy/123",
                    "salary": {"from": 100000, "to": 150000, "currency": "RUR"},
                    "snippet": {"requirement": "Опыт работы", "responsibility": "Разработка"},
                    "experience": {"name": "От 1 года"},
                    "employment": {"name": "Полная занятость"},
                    "area": {"name": "Москва"},
                    "employer": {"name": "Яндекс"},
                },
                {
                    "name": "Java Developer",
                    "alternate_url": "https://hh.ru/vacancy/456",
                    "salary": None,
                    "snippet": {"requirement": "Знание Java", "responsibility": "Разработка"},
                    "experience": {"name": "От 2 лет"},
                    "employment": {"name": "Удаленная работа"},
                    "area": {"name": "Санкт-Петербург"},
                    "employer": {"name": "Сбер"},
                },
            ]
        }
        mock_get.return_value = mock_response

        api = HeadHunterAPI()
        vacancies = api.get_vacancies("Python")

        assert len(vacancies) == 2
        assert vacancies[0]["name"] == "Python Developer"
        assert vacancies[1]["name"] == "Java Developer"

    @patch("api.requests.get")
    def test_get_vacancies_empty_response(self, mock_get: Any) -> Any:
        """Тест получения пустого ответа"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {}
        mock_get.return_value = mock_response

        api = HeadHunterAPI()
        vacancies = api.get_vacancies("Python")

        assert vacancies == []

    @patch("api.requests.get")
    def test_get_vacancies_no_items_key(self, mock_get: Any) -> Any:
        """Тест ответа без ключа items"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"other_key": []}
        mock_get.return_value = mock_response

        api = HeadHunterAPI()
        vacancies = api.get_vacancies("Python")

        assert vacancies == []

    @patch("api.requests.get")
    def test_get_vacancies_http_error(self, mock_get: Any) -> Any:
        """Тест HTTP ошибки при получении вакансий"""
        mock_response = Mock()
        mock_response.status_code = 404
        mock_response.raise_for_status.side_effect = Exception("404 Not Found")
        mock_get.return_value = mock_response

        api = HeadHunterAPI()
        vacancies = api.get_vacancies("Python")

        assert vacancies == []

    @patch("api.requests.get")
    def test_get_vacancies_json_error(self, mock_get: Any) -> Any:
        """Тест ошибки парсинга JSON"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.side_effect = Exception("Invalid JSON")
        mock_get.return_value = mock_response

        api = HeadHunterAPI()
        vacancies = api.get_vacancies("Python")

        assert vacancies == []

    @patch("api.requests.get")
    def test_get_vacancies_connection_error(self, mock_get: Any) -> Any:
        """Тест ошибки соединения"""
        mock_get.side_effect = Exception("Connection refused")

        api = HeadHunterAPI()
        vacancies = api.get_vacancies("Python")

        assert vacancies == []

    def test_get_vacancies_with_empty_keyword(self) -> Any:
        """Тест получения вакансий с пустым ключевым словом"""
        api = HeadHunterAPI()

        # Это должно работать без ошибок
        with patch("api.requests.get") as mock_get:
            mock_response = Mock()
            mock_response.status_code = 200
            mock_response.json.return_value = {"items": []}
            mock_get.return_value = mock_response

            vacancies = api.get_vacancies("")
            assert isinstance(vacancies, list)

    @patch("api.requests.get")
    def test_get_vacancies_with_special_characters(self, mock_get: Any) -> Any:
        """Тест получения вакансий со специальными символами"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"items": []}
        mock_get.return_value = mock_response

        api = HeadHunterAPI()

        # Тестируем разные типы запросов
        test_cases = [
            "Python & Django",
            "C# Developer",
            "C++ программист",
            "JavaScript/TypeScript",
            "SQL (PostgreSQL)",
            "Тест-инженер (QA)",
        ]

        for query in test_cases:
            api.get_vacancies(query)

            # Проверяем, что запрос отправлен с правильным текстом
            mock_get.assert_called()
            args, kwargs = mock_get.call_args
            assert kwargs["params"]["text"] == query
            mock_get.reset_mock()
