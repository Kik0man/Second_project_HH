import json
import os
from typing import Any

from src.abstract_classes import FileHandler


class JSONSaver(FileHandler):
    """Класс для сохранения вакансий в JSON-файл"""

    def __init__(self, filename: str = "vacancies.json"):
        self.filename = filename
        self._ensure_file_exists()

    def _ensure_file_exists(self) -> None:
        """Создаёт файл, если его нет"""
        if not os.path.exists(self.filename):
            with open(self.filename, "w", encoding="utf-8") as f:
                json.dump([], f)

    def add_vacancy(self, vacancy: Any) -> None:
        """Добавление вакансии в файл"""
        data = self._read_file()

        # Проверяем, нет ли уже такой вакансии
        if not any(v.get("url") == vacancy.url for v in data):
            data.append(vacancy.to_dict())
            self._write_file(data)
            print(f"✓ Вакансия '{vacancy.title}' добавлена")
        else:
            print(f"✗ Вакансия '{vacancy.title}' уже есть в файле")

    def add_vacancies(self, vacancies: list) -> None:
        """Добавление списка вакансий в файл"""
        added_count = 0
        for vacancy in vacancies:
            self.add_vacancy(vacancy)
            added_count += 1
        print(f"\n✓ Добавлено {added_count} вакансий в файл {self.filename}")

    def get_vacancies(self, criteria: Any) -> Any:
        """Получение вакансий по критериям"""
        data = self._read_file()

        if not criteria:
            return data

        filtered_data = []
        for vacancy in data:
            match = True
            for key, value in criteria.items():
                if key == "keyword":
                    # Поиск по ключевому слову в тексте
                    search_text = (
                        vacancy.get("title", "") + vacancy.get("description", "") + vacancy.get("requirements", "")
                    ).lower()
                    if value.lower() not in search_text:
                        match = False
                        break
                elif key == "salary_from":
                    # Фильтр по минимальной зарплате
                    salary_from = vacancy.get("salary", {}).get("from", 0)
                    if salary_from < value:
                        match = False
                        break
                elif key == "salary_to":
                    # Фильтр по максимальной зарплате
                    salary_to = vacancy.get("salary", {}).get("to", float("inf"))
                    if salary_to > value:
                        match = False
                        break
                else:
                    # Фильтр по другим полям
                    if vacancy.get(key, "").lower() != str(value).lower():
                        match = False
                        break

            if match:
                filtered_data.append(vacancy)

        return filtered_data

    def delete_vacancy(self, vacancy: Any) -> None:
        """Удаление вакансии из файла"""
        data = self._read_file()
        initial_count = len(data)

        # Удаляем вакансию с таким URL
        data = [v for v in data if v.get("url") != vacancy.url]

        if len(data) < initial_count:
            self._write_file(data)
            print(f"✓ Вакансия '{vacancy.title}' удалена")
        else:
            print(f"✗ Вакансия '{vacancy.title}' не найдена")

    def clear_file(self) -> None:
        """Очистка файла"""
        confirm = input("Вы уверены, что хотите очистить файл? (да/нет): ")
        if confirm.lower() == "да":
            self._write_file([])
            print("✓ Файл очищен")
        else:
            print("✗ Очистка отменена")

    def _read_file(self) -> Any:
        """Чтение данных из файла"""
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _write_file(self, data: list[dict[str, Any]]) -> None:
        """Запись данных в файл"""
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
