import os
import sys
from typing import Any
from unittest.mock import patch

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

try:
    from utils import filter_vacancies, get_top_vacancies, get_vacancies_by_salary, print_vacancies, sort_vacancies
    from vacancy import Vacancy
except ImportError:
    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
    from src.utils import filter_vacancies, get_top_vacancies, get_vacancies_by_salary, print_vacancies, sort_vacancies
    from src.vacancy import Vacancy


class TestUtils:
    """Тесты для вспомогательных функций"""

    def test_filter_vacancies_with_keywords(self) -> Any:
        """Тест фильтрации по ключевым словам"""
        vacancies = [
            Vacancy(
                title="Python Developer",
                url="url1",
                salary={"from": 100000},
                description="Разработка на Python и Django",
                requirements="Знание Python, опыт работы",
            ),
            Vacancy(
                title="Java Developer",
                url="url2",
                salary={"from": 120000},
                description="Разработка на Java",
                requirements="Знание Java, Spring",
            ),
            Vacancy(
                title="JavaScript Developer",
                url="url3",
                salary={"from": 90000},
                description="Разработка на JavaScript",
                requirements="Знание JS, React",
            ),
        ]

        # Одно ключевое слово
        filtered = filter_vacancies(vacancies, ["Python"])
        assert len(filtered) == 1
        assert filtered[0].title == "Python Developer"

        # Два ключевых слова (И)
        filtered = filter_vacancies(vacancies, ["Разработка", "на"])
        assert len(filtered) == 3  # Все вакансии содержат оба слова

        # Ключевое слово в требованиях
        filtered = filter_vacancies(vacancies, ["Spring"])
        assert len(filtered) == 1
        assert filtered[0].title == "Java Developer"

        # Несуществующее ключевое слово
        filtered = filter_vacancies(vacancies, ["C++"])
        assert len(filtered) == 0

        # Пустой список ключевых слов
        filtered = filter_vacancies(vacancies, [])
        assert len(filtered) == 3  # Все вакансии

    def test_filter_vacancies_case_insensitive(self) -> Any:
        """Тест регистронезависимой фильтрации"""
        vacancies = [
            Vacancy(
                title="Python Developer",
                url="url",
                salary={"from": 100000},
                description="PYTHON разработка",
                requirements="Знание PYTHON",
            )
        ]

        # Разные регистры
        test_cases = ["python", "PYTHON", "Python", "PyThOn"]

        for keyword in test_cases:
            filtered = filter_vacancies(vacancies, [keyword])
            assert len(filtered) == 1

    def test_filter_vacancies_multiple_words(self) -> Any:
        """Тест фильтрации по нескольким словам"""
        vacancies = [
            Vacancy(
                title="Senior Python Django Developer",
                url="url1",
                salary={"from": 200000},
                description="Разработка на Python с использованием Django",
                requirements="Опыт работы с Python и Django",
            ),
            Vacancy(
                title="Python Developer",
                url="url2",
                salary={"from": 100000},
                description="Разработка на Python",
                requirements="Знание Python",
            ),
            Vacancy(
                title="Django Developer",
                url="url3",
                salary={"from": 150000},
                description="Разработка на Django",
                requirements="Знание Django",
            ),
        ]

        # Ищем Python И Django
        filtered = filter_vacancies(vacancies, ["Python", "Django"])
        assert len(filtered) == 1
        assert filtered[0].title == "Senior Python Django Developer"

        # Ищем Python ИЛИ Django (используя отдельные фильтры)
        python_only = filter_vacancies(vacancies, ["Python"])
        django_only = filter_vacancies(vacancies, ["Django"])
        assert len(python_only) == 2  # Senior Python Django Developer и Python Developer
        assert len(django_only) == 2  # Senior Python Django Developer и Django Developer

    def test_filter_vacancies_empty_vacancies(self) -> Any:
        """Тест фильтрации пустого списка вакансий"""
        filtered = filter_vacancies([], ["Python"])
        assert filtered == []

    def test_filter_vacancies_with_special_characters(self) -> Any:
        """Тест фильтрации со специальными символами"""
        vacancies = [
            Vacancy(
                title="C++ Developer",
                url="url1",
                salary={"from": 100000},
                description="Разработка на C++",
                requirements="Знание C++",
            ),
            Vacancy(
                title="C# Developer",
                url="url2",
                salary={"from": 120000},
                description="Разработка на C#",
                requirements="Знание C#",
            ),
            Vacancy(
                title=".NET Developer",
                url="url3",
                salary={"from": 130000},
                description="Разработка на .NET",
                requirements="Знание .NET",
            ),
        ]

        # Фильтрация по C++
        filtered = filter_vacancies(vacancies, ["C++"])
        assert len(filtered) == 1
        assert filtered[0].title == "C++ Developer"

        # Фильтрация по C#
        filtered = filter_vacancies(vacancies, ["C#"])
        assert len(filtered) == 1
        assert filtered[0].title == "C# Developer"

        # Фильтрация по .NET
        filtered = filter_vacancies(vacancies, [".NET"])
        assert len(filtered) == 1
        assert filtered[0].title == ".NET Developer"

    def test_sort_vacancies_descending(self) -> Any:
        """Тест сортировки по убыванию зарплаты"""
        vacancies = [
            Vacancy("Low", "url1", {"from": 50000}, "Desc"),  # 50000
            Vacancy("High", "url2", {"from": 200000, "to": 300000}, "Desc"),  # 250000
            Vacancy("Medium", "url3", {"from": 100000, "to": 150000}, "Desc"),  # 125000
            Vacancy("No Salary", "url4", {}, "Desc"),  # 0
            Vacancy("Only To", "url5", {"to": 180000}, "Desc"),  # 180000
        ]

        sorted_vacancies = sort_vacancies(vacancies)

        # Проверяем порядок (по убыванию)
        assert sorted_vacancies[0].title == "High"  # 250000
        assert sorted_vacancies[1].title == "Only To"  # 180000
        assert sorted_vacancies[2].title == "Medium"  # 125000
        assert sorted_vacancies[3].title == "Low"  # 50000
        assert sorted_vacancies[4].title == "No Salary"  # 0

    def test_sort_vacancies_equal_salaries(self) -> Any:
        """Тест сортировки с одинаковыми зарплатами"""
        vacancies = [
            Vacancy("Job A", "url1", {"from": 100000}, "Desc"),
            Vacancy("Job B", "url2", {"from": 100000}, "Desc"),
            Vacancy("Job C", "url3", {"from": 100000}, "Desc"),
        ]

        sorted_vacancies = sort_vacancies(vacancies)

        # При одинаковых зарплатах порядок должен сохраниться (стабильная сортировка)
        assert sorted_vacancies[0].title == "Job A"
        assert sorted_vacancies[1].title == "Job B"
        assert sorted_vacancies[2].title == "Job C"

    def test_sort_vacancies_empty_list(self) -> Any:
        """Тест сортировки пустого списка"""
        sorted_vacancies = sort_vacancies([])
        assert sorted_vacancies == []

    def test_sort_vacancies_single_element(self) -> Any:
        """Тест сортировки списка с одним элементом"""
        vacancies = [Vacancy("Single", "url", {"from": 100000}, "Desc")]

        sorted_vacancies = sort_vacancies(vacancies)

        assert len(sorted_vacancies) == 1
        assert sorted_vacancies[0].title == "Single"

    def test_get_top_vacancies(self) -> Any:
        """Тест получения топ N вакансий"""
        vacancies = [
            Vacancy("Job 1", "url1", {"from": 100000}, "Desc"),
            Vacancy("Job 2", "url2", {"from": 200000}, "Desc"),
            Vacancy("Job 3", "url3", {"from": 300000}, "Desc"),
            Vacancy("Job 4", "url4", {"from": 400000}, "Desc"),
            Vacancy("Job 5", "url5", {"from": 500000}, "Desc"),
        ]

        # Топ 3
        top_3 = get_top_vacancies(vacancies, 3)
        assert len(top_3) == 3
        assert top_3[0].title == "Job 1"
        assert top_3[1].title == "Job 2"
        assert top_3[2].title == "Job 3"

        # Топ 0
        top_0 = get_top_vacancies(vacancies, 0)
        assert top_0 == []

        # Топ больше, чем есть
        top_10 = get_top_vacancies(vacancies, 10)
        assert len(top_10) == 5

        # Топ 1
        top_1 = get_top_vacancies(vacancies, 1)
        assert len(top_1) == 1
        assert top_1[0].title == "Job 1"

    def test_get_top_vacancies_empty_list(self) -> Any:
        """Тест получения топ N из пустого списка"""
        top = get_top_vacancies([], 5)
        assert top == []

    def test_get_top_vacancies_negative_n(self) -> Any:
        """Тест получения топ с отрицательным N"""
        vacancies = [Vacancy("Job", "url", {"from": 100000}, "Desc")]

        top = get_top_vacancies(vacancies, -1)
        # При отрицательном N должен вернуться пустой список
        assert top == []

    def test_get_vacancies_by_salary_empty_range(self) -> Any:
        """Тест фильтрации с пустым диапазоном"""
        vacancies = [Vacancy("Job", "url", {"from": 100000}, "Desc")]

        filtered = get_vacancies_by_salary(vacancies, "")
        assert len(filtered) == 1  # Все вакансии

    def test_get_vacancies_by_salary_invalid_format(self) -> Any:
        """Тест фильтрации с неверным форматом диапазона"""
        vacancies = [Vacancy("Job", "url", {"from": 100000}, "Desc")]

        # Неправильные форматы
        invalid_formats = ["abc", "100-200-300", "100-", "-", "100 000-200 000"]

        for salary_range in invalid_formats:
            filtered = get_vacancies_by_salary(vacancies, salary_range)
            # При ошибке должны вернуться все вакансии
            assert len(filtered) == 1

    def test_get_vacancies_by_salary_with_spaces(self) -> Any:
        """Тест фильтрации с пробелами в диапазоне"""
        vacancies = [Vacancy("Job", "url", {"from": 100000, "to": 150000}, "Desc")]  # avg = 125000

        # Диапазоны с пробелами
        test_cases = ["100000 - 150000", " 100000-150000 ", "100000 -150000", "100000- 150000"]

        for salary_range in test_cases:
            filtered = get_vacancies_by_salary(vacancies, salary_range)
            # Должна пройти фильтрация
            assert len(filtered) == 1

    def test_get_vacancies_by_salary_no_matching(self) -> Any:
        """Тест фильтрации без совпадений"""
        vacancies = [
            Vacancy("Low", "url1", {"from": 50000}, "Desc"),  # 50000
            Vacancy("High", "url2", {"from": 200000}, "Desc"),  # 200000
        ]

        # Диапазон, в который не попадают вакансии
        filtered = get_vacancies_by_salary(vacancies, "100000-150000")
        assert len(filtered) == 0

    def test_get_vacancies_by_salary_edge_cases(self) -> Any:
        """Тест граничных случаев фильтрации"""
        vacancies = [
            Vacancy("Exactly 100k", "url1", {"from": 100000}, "Desc"),  # 100000
            Vacancy("Exactly 200k", "url2", {"from": 200000}, "Desc"),  # 200000
        ]

        # Граничные значения
        filtered = get_vacancies_by_salary(vacancies, "100000-200000")
        assert len(filtered) == 2  # Обе вакансии

        filtered = get_vacancies_by_salary(vacancies, "100001-199999")
        assert len(filtered) == 0  # Ни одна не попадает точно в диапазон

    @patch("builtins.print")
    def test_print_vacancies(self, mock_print: Any) -> Any:
        """Тест вывода вакансий"""
        vacancies = [
            Vacancy(
                title="Python Developer",
                url="https://hh.ru/vacancy/123",
                salary={"from": 100000, "to": 150000, "currency": "RUR"},
                description="Разработка на Python",
                employer="Яндекс",
            ),
            Vacancy(
                title="Java Developer",
                url="https://hh.ru/vacancy/456",
                salary={"from": 120000},
                description="Разработка на Java",
                employer="Сбер",
            ),
        ]

        print_vacancies(vacancies)

        # Проверяем, что print был вызван
        assert mock_print.called

        # Проверяем основные элементы вывода
        calls = [str(call) for call in mock_print.call_args_list]
        output = "".join(calls)

        assert "Найдено 2 вакансий" in output
        assert "Python Developer" in output
        assert "Java Developer" in output
        assert "100,000 - 150,000 RUR" in output
        assert "от 120,000 руб." in output
        assert "Яндекс" in output
        assert "Сбер" in output

    @patch("builtins.print")
    def test_print_vacancies_empty(self, mock_print: Any) -> Any:
        """Тест вывода пустого списка вакансий"""
        print_vacancies([])

        mock_print.assert_called_with("✗ Вакансии не найдены")

    @patch("builtins.print")
    def test_print_vacancies_single(self, mock_print: Any) -> Any:
        """Тест вывода одной вакансии"""
        vacancies = [
            Vacancy(
                title="Single Job",
                url="https://hh.ru/vacancy/123",
                salary={"from": 100000},
                description="Описание",
                employer="Компания",
            )
        ]

        print_vacancies(vacancies)

        # Проверяем, что есть заголовок с количеством
        calls = [str(call) for call in mock_print.call_args_list]
        output = "".join(calls)

        assert "Найдено 1 вакансий" in output
        assert "Single Job" in output

    def test_integration_filter_sort_top(self) -> Any:
        """Интеграционный тест: фильтрация + сортировка + топ"""
        vacancies = [
            Vacancy("Python Low", "url1", {"from": 50000}, "Python разработчик"),
            Vacancy("Python High", "url2", {"from": 200000}, "Python senior разработчик"),
            Vacancy("Java Medium", "url3", {"from": 100000}, "Java разработчик"),
            Vacancy("JavaScript", "url4", {"from": 80000}, "JavaScript разработчик"),
            Vacancy("Python Medium", "url5", {"from": 120000}, "Python middle разработчик"),
        ]

        # 1. Фильтрация по Python
        filtered = filter_vacancies(vacancies, ["Python"])
        assert len(filtered) == 3

        # 2. Сортировка по зарплате
        sorted_vacancies = sort_vacancies(filtered)
        assert sorted_vacancies[0].title == "Python High"  # 200000
        assert sorted_vacancies[1].title == "Python Medium"  # 120000
        assert sorted_vacancies[2].title == "Python Low"  # 50000

        # 3. Топ 2
        top_2 = get_top_vacancies(sorted_vacancies, 2)
        assert len(top_2) == 2
        assert top_2[0].title == "Python High"
        assert top_2[1].title == "Python Medium"
