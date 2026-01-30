import json
import os
import sys
from typing import Any
from unittest.mock import patch

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

try:
    from file_handler import JSONSaver
    from vacancy import Vacancy
except ImportError:
    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
    from src.file_handler import JSONSaver
    from src.vacancy import Vacancy


class TestJSONSaver:
    """Тесты для класса JSONSaver"""

    def test_init_default_filename(self) -> Any:
        """Тест инициализации с именем файла по умолчанию"""
        saver = JSONSaver()
        assert saver.filename == "vacancies.json"

    def test_init_custom_filename(self) -> Any:
        """Тест инициализации с кастомным именем файла"""
        saver = JSONSaver("custom.json")
        assert saver.filename == "custom.json"

    def test_add_vacancy_new(self, tmp_path: Any) -> Any:
        """Тест добавления новой вакансии"""
        test_file = tmp_path / "test.json"

        # Создаем начальный файл с данными
        initial_data = [
            {
                "title": "Existing Job",
                "url": "https://hh.ru/vacancy/1",
                "salary": {"from": 50000},
                "description": "Existing job",
            }
        ]

        with open(test_file, "w", encoding="utf-8") as f:
            json.dump(initial_data, f)

        saver = JSONSaver(str(test_file))

        # Создаем новую вакансию
        new_vacancy = Vacancy(
            title="New Job", url="https://hh.ru/vacancy/2", salary={"from": 100000}, description="New job description"
        )

        # Добавляем вакансию
        saver.add_vacancy(new_vacancy)

        # Читаем файл
        with open(test_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Проверяем, что обе вакансии есть
        assert len(data) == 2
        assert data[0]["title"] == "Existing Job"
        assert data[1]["title"] == "New Job"
        assert data[1]["url"] == "https://hh.ru/vacancy/2"
        assert data[1]["salary"]["from"] == 100000

    def test_add_vacancy_duplicate(self, tmp_path: Any) -> Any:
        """Тест добавления дублирующей вакансии"""
        test_file = tmp_path / "test.json"

        # Создаем начальный файл
        initial_data = [
            {
                "title": "Python Developer",
                "url": "https://hh.ru/vacancy/123",
                "salary": {"from": 100000},
                "description": "Job description",
            }
        ]

        with open(test_file, "w", encoding="utf-8") as f:
            json.dump(initial_data, f)

        saver = JSONSaver(str(test_file))

        # Создаем вакансию с тем же URL (дубликат)
        duplicate_vacancy = Vacancy(
            title="Python Developer (Дубликат)",
            url="https://hh.ru/vacancy/123",  # Тот же URL
            salary={"from": 120000},  # Другая зарплата
            description="Другое описание",
        )

        # Добавляем дубликат
        saver.add_vacancy(duplicate_vacancy)

        # Читаем файл
        with open(test_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Должна остаться только одна вакансия (дубликат не добавлен)
        assert len(data) == 1
        assert data[0]["title"] == "Python Developer"  # Оригинальное название
        assert data[0]["salary"]["from"] == 100000  # Оригинальная зарплата

    def test_add_vacancy_to_empty_file(self, tmp_path: Any) -> Any:
        """Тест добавления вакансии в пустой файл"""
        test_file = tmp_path / "test.json"

        # Создаем пустой файл
        with open(test_file, "w", encoding="utf-8") as f:
            json.dump([], f)

        saver = JSONSaver(str(test_file))

        vacancy = Vacancy(
            title="First Job", url="https://hh.ru/vacancy/1", salary={"from": 100000}, description="First job"
        )

        saver.add_vacancy(vacancy)

        with open(test_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        assert len(data) == 1
        assert data[0]["title"] == "First Job"

    def test_get_vacancies_with_keyword_criteria(self, tmp_path: Any) -> Any:
        """Тест фильтрации по ключевому слову"""
        test_file = tmp_path / "test.json"

        test_data = [
            {
                "title": "Python Developer",
                "url": "url1",
                "salary": {"from": 100000},
                "description": "Разработка на Python",
                "requirements": "Знание Python, Django",
            },
            {
                "title": "Java Developer",
                "url": "url2",
                "salary": {"from": 120000},
                "description": "Разработка на Java",
                "requirements": "Знание Java, Spring",
            },
            {
                "title": "JavaScript Developer",
                "url": "url3",
                "salary": {"from": 90000},
                "description": "Разработка на JavaScript",
                "requirements": "Знание React, Node.js",
            },
        ]

        with open(test_file, "w", encoding="utf-8") as f:
            json.dump(test_data, f)

        saver = JSONSaver(str(test_file))

        # Ищем Python
        python_vacancies = saver.get_vacancies({"keyword": "python"})
        assert len(python_vacancies) == 1
        assert python_vacancies[0]["title"] == "Python Developer"

        # Ищем Java
        java_vacancies = saver.get_vacancies({"keyword": "java"})
        assert len(java_vacancies) == 2  # Java Developer и JavaScript Developer

        # Ищем React
        react_vacancies = saver.get_vacancies({"keyword": "react"})
        assert len(react_vacancies) == 1
        assert react_vacancies[0]["title"] == "JavaScript Developer"

        # Ищем несуществующее слово
        no_vacancies = saver.get_vacancies({"keyword": "c++"})
        assert len(no_vacancies) == 0

    def test_get_vacancies_with_multiple_criteria(self, tmp_path: Any) -> Any:
        """Тест фильтрации по нескольким критериям"""
        test_file = tmp_path / "test.json"

        test_data = [
            {
                "title": "Python Junior",
                "url": "url1",
                "salary": {"from": 50000, "to": 80000},
                "description": "Python разработчик начального уровня",
            },
            {
                "title": "Python Middle",
                "url": "url2",
                "salary": {"from": 100000, "to": 150000},
                "description": "Python разработчик среднего уровня",
            },
            {"title": "Java Developer", "url": "url3", "salary": {"from": 120000}, "description": "Java разработчик"},
            {
                "title": "Python Senior",
                "url": "url4",
                "salary": {"from": 200000},
                "description": "Python старший разработчик",
            },
        ]

        with open(test_file, "w", encoding="utf-8") as f:
            json.dump(test_data, f)

        saver = JSONSaver(str(test_file))

        # Ищем Python с зарплатой от 100000
        criteria = {"keyword": "python", "salary_from": 100000}
        results = saver.get_vacancies(criteria)

        # Должны быть Python Middle и Python Senior
        assert len(results) == 2
        titles = [r["title"] for r in results]
        assert "Python Middle" in titles
        assert "Python Senior" in titles

    def test_get_vacancies_with_field_criteria(self, tmp_path: Any) -> Any:
        """Тест фильтрации по полям"""
        test_file = tmp_path / "test.json"

        test_data = [
            {"title": "Job 1", "url": "url1", "salary": {}, "description": "Desc", "employer": "Company A"},
            {"title": "Job 2", "url": "url2", "salary": {}, "description": "Desc", "employer": "Company B"},
            {"title": "Job 3", "url": "url3", "salary": {}, "description": "Desc", "employer": "Company A"},
        ]

        with open(test_file, "w", encoding="utf-8") as f:
            json.dump(test_data, f)

        saver = JSONSaver(str(test_file))

        # Ищем по работодателю
        company_a_vacancies = saver.get_vacancies({"employer": "Company A"})
        assert len(company_a_vacancies) == 2

        company_b_vacancies = saver.get_vacancies({"employer": "Company B"})
        assert len(company_b_vacancies) == 1

        # Ищем по несуществующему работодателю
        no_vacancies = saver.get_vacancies({"employer": "Company C"})
        assert len(no_vacancies) == 0

    def test_delete_vacancy_existing(self, tmp_path: Any) -> Any:
        """Тест удаления существующей вакансии"""
        test_file = tmp_path / "test.json"

        test_data = [
            {"title": "Job 1", "url": "https://hh.ru/vacancy/1", "salary": {"from": 100000}, "description": "Desc 1"},
            {"title": "Job 2", "url": "https://hh.ru/vacancy/2", "salary": {"from": 120000}, "description": "Desc 2"},
        ]

        with open(test_file, "w", encoding="utf-8") as f:
            json.dump(test_data, f)

        saver = JSONSaver(str(test_file))

        # Создаем вакансию для удаления (только URL важен)
        vacancy_to_delete = Vacancy(
            title="Job 1",
            url="https://hh.ru/vacancy/1",  # Этот URL будет искаться
            salary={"from": 100000},
            description="Desc 1",
        )

        saver.delete_vacancy(vacancy_to_delete)

        with open(test_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Должна остаться одна вакансия
        assert len(data) == 1
        assert data[0]["title"] == "Job 2"

    def test_delete_vacancy_nonexistent(self, tmp_path: Any) -> Any:
        """Тест удаления несуществующей вакансии"""
        test_file = tmp_path / "test.json"

        test_data = [
            {"title": "Job 1", "url": "https://hh.ru/vacancy/1", "salary": {"from": 100000}, "description": "Desc 1"}
        ]

        with open(test_file, "w", encoding="utf-8") as f:
            json.dump(test_data, f)

        saver = JSONSaver(str(test_file))

        # Создаем вакансию, которой нет в файле
        nonexistent_vacancy = Vacancy(
            title="Nonexistent", url="https://hh.ru/vacancy/999", salary={"from": 200000}, description="Nonexistent"
        )

        saver.delete_vacancy(nonexistent_vacancy)

        with open(test_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Данные не должны измениться
        assert len(data) == 1
        assert data[0]["title"] == "Job 1"

    def test_delete_vacancy_from_empty_file(self, tmp_path: Any) -> Any:
        """Тест удаления из пустого файла"""
        test_file = tmp_path / "test.json"

        # Создаем пустой файл
        with open(test_file, "w", encoding="utf-8") as f:
            json.dump([], f)

        saver = JSONSaver(str(test_file))

        vacancy = Vacancy("Test", "url", {"from": 100000}, "Desc")

        saver.delete_vacancy(vacancy)

        with open(test_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        assert data == []

    @patch("builtins.input")
    def test_clear_file_confirmed(self, mock_input: Any, tmp_path: Any) -> Any:
        """Тест очистки файла с подтверждением"""
        test_file = tmp_path / "test.json"

        test_data = [{"title": "Job 1", "url": "url1", "salary": {"from": 100000}, "description": "Desc"}]

        with open(test_file, "w", encoding="utf-8") as f:
            json.dump(test_data, f)

        saver = JSONSaver(str(test_file))

        # Мокаем ввод пользователя
        mock_input.return_value = "да"

        saver.clear_file()

        with open(test_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        assert data == []
        mock_input.assert_called_once_with("Вы уверены, что хотите очистить файл? (да/нет): ")

    @patch("builtins.input")
    def test_clear_file_cancelled(self, mock_input: Any, tmp_path: Any) -> Any:
        """Тест отмены очистки файла"""
        test_file = tmp_path / "test.json"

        test_data = [{"title": "Job 1", "url": "url1", "salary": {"from": 100000}, "description": "Desc"}]

        with open(test_file, "w", encoding="utf-8") as f:
            json.dump(test_data, f)

        saver = JSONSaver(str(test_file))

        # Мокаем ввод пользователя (отмена)
        mock_input.return_value = "нет"

        saver.clear_file()

        with open(test_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Данные не должны измениться
        assert len(data) == 1
        assert data[0]["title"] == "Job 1"

    @patch("builtins.input")
    def test_clear_file_different_confirmations(self, mock_input: Any, tmp_path: Any) -> Any:
        """Тест разных вариантов подтверждения"""
        test_file = tmp_path / "test.json"

        test_data = [{"title": "Job", "url": "url", "salary": {}, "description": "Desc"}]

        with open(test_file, "w", encoding="utf-8") as f:
            json.dump(test_data, f)

        saver = JSONSaver(str(test_file))

        # Тестируем разные варианты подтверждения
        confirmations = ["да", "Да", "ДА", "дА"]

        for confirmation in confirmations:
            mock_input.return_value = confirmation

            # Восстанавливаем данные перед каждым тестом
            with open(test_file, "w", encoding="utf-8") as f:
                json.dump(test_data, f)

            saver.clear_file()

            with open(test_file, "r", encoding="utf-8") as f:
                data = json.load(f)

            # Все варианты должны очистить файл
            assert data == []

    @patch("builtins.input")
    def test_clear_file_no_confirmation(self, mock_input: Any, tmp_path: Any) -> Any:
        """Тест без подтверждения"""
        test_file = tmp_path / "test.json"

        test_data = [{"title": "Job", "url": "url", "salary": {}, "description": "Desc"}]

        with open(test_file, "w", encoding="utf-8") as f:
            json.dump(test_data, f)

        saver = JSONSaver(str(test_file))

        # Мокаем ввод пользователя (пустая строка)
        mock_input.return_value = ""

        saver.clear_file()

        with open(test_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Данные не должны измениться
        assert len(data) == 1

    def test_read_file_file_not_found(self, tmp_path: Any) -> Any:
        """Тест чтения несуществующего файла"""
        test_file = tmp_path / "nonexistent.json"

        saver = JSONSaver(str(test_file))

        # Файл не существует, должен вернуться пустой список
        with patch("file_handler.open", side_effect=FileNotFoundError):
            data = saver._read_file()
            assert data == []

    def test_read_file_json_decode_error(self, tmp_path: Any) -> Any:
        """Тест чтения файла с ошибкой JSON"""
        test_file = tmp_path / "invalid.json"

        # Создаем файл с невалидным JSON
        with open(test_file, "w", encoding="utf-8") as f:
            f.write("{invalid json")

        saver = JSONSaver(str(test_file))

        data = saver._read_file()

        # При ошибке парсинга должен вернуться пустой список
        assert data == []

    def test_write_file(self, tmp_path: Any) -> Any:
        """Тест записи в файл"""
        test_file = tmp_path / "test.json"

        saver = JSONSaver(str(test_file))

        test_data = [
            {"title": "Job 1", "url": "url1", "salary": {"from": 100000}, "description": "Desc 1"},
            {"title": "Job 2", "url": "url2", "salary": {"from": 120000}, "description": "Desc 2"},
        ]

        saver._write_file(test_data)

        # Читаем и проверяем
        with open(test_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        assert len(data) == 2
        assert data[0]["title"] == "Job 1"
        assert data[1]["title"] == "Job 2"

        # Проверяем, что записано с правильными параметрами
        with open(test_file, "r", encoding="utf-8") as f:
            content = f.read()
            # Должен быть форматированный JSON с отступами
            assert '  "title": "Job 1"' in content
