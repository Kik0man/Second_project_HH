from typing import Any

import requests


class HeadHunterAPI:
    """Класс для работы с API HeadHunter"""

    def __init__(self) -> None:
        """Инициализация API для hh.ru"""
        self.base_url = "https://api.hh.ru/vacancies"

    def connect(self) -> None:
        """Подключение к API"""
        print("Подключение к API hh.ru...")
        try:
            test_response = requests.get(
                self.base_url, params={"text": "test", "per_page": 1}, timeout=5  # type: ignore
            )
            if test_response.status_code == 200:
                print("✓ Успешно подключено к API hh.ru")
            else:
                print(f"✗ Ошибка подключения: {test_response.status_code}")
        except Exception as e:
            print(f"✗ Ошибка подключения: {e}")

    def get_vacancies(self, keyword: str, **kwargs: Any) -> Any:
        """
        Получение вакансий по ключевому слову

        Args:
            keyword: Ключевое слово для поиска
            **kwargs: Дополнительные параметры

        Returns:
            Список словарей с вакансиями
        """
        params = {
            "text": keyword,
            "per_page": kwargs.get("per_page", 50),
            "page": kwargs.get("page", 0),
            "search_field": kwargs.get("search_field", "name"),
            "only_with_salary": kwargs.get("only_with_salary", False),
        }

        # Добавляем дополнительные параметры, если они есть
        if "area" in kwargs:
            params["area"] = kwargs["area"]

        try:
            response = requests.get(self.base_url, params=params, timeout=10)  # type: ignore
            response.raise_for_status()
            data = response.json()

            if "items" in data:
                return data["items"]
            else:
                print(f"В ответе нет ключа 'items'. Ответ: {data}")
                return []

        except requests.exceptions.Timeout:
            print("Ошибка: Превышено время ожидания ответа от сервера")
            return []
        except requests.exceptions.HTTPError as e:
            print(f"Ошибка HTTP: {e}")
            return []
        except requests.exceptions.RequestException as e:
            print(f"Ошибка подключения: {e}")
            return []
        except Exception as e:
            print(f"Неожиданная ошибка: {e}")
            return []
