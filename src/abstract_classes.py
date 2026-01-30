from abc import ABC, abstractmethod
from typing import Any


class API(ABC):
    """Абстрактный класс для работы с API сервисов с вакансиями"""

    @abstractmethod
    def connect(self) -> None:
        """Подключение к API"""
        pass

    @abstractmethod
    def get_vacancies(self, keyword: str, **kwargs: Any) -> list[dict[str, Any]]:
        """Получение вакансий по ключевому слову"""
        pass


class FileHandler(ABC):
    """Абстрактный класс для работы с файлами"""

    @abstractmethod
    def add_vacancy(self, vacancy: Any) -> None:
        """Добавление вакансии в файл"""
        pass

    @abstractmethod
    def get_vacancies(self, criteria: Any) -> None:
        """Получение вакансий из файла по критериям"""
        pass

    @abstractmethod
    def delete_vacancy(self, vacancy: Any) -> None:
        """Удаление вакансии из файла"""
        pass

    @abstractmethod
    def clear_file(self) -> None:
        """Очистка файла"""
        pass
