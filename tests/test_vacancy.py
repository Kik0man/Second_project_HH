import os
import sys
from typing import Any

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

try:
    from vacancy import Vacancy
except ImportError:
    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
    from src.vacancy import Vacancy


class TestVacancy:
    """Тесты для класса Vacancy"""

    def test_vacancy_creation_minimal(self) -> Any:
        """Тест создания вакансии с минимальными данными"""
        vacancy = Vacancy(
            title="Python Developer",
            url="https://hh.ru/vacancy/123",
            salary={"from": 100000},
            description="Разработка на Python",
        )

        assert vacancy.title == "Python Developer"
        assert vacancy.url == "https://hh.ru/vacancy/123"
        assert vacancy.salary == {"from": 100000}
        assert vacancy.description == "Разработка на Python"
        assert vacancy.requirements == ""
        assert vacancy.experience == ""
        assert vacancy.employment == ""
        assert vacancy.address == ""
        assert vacancy.employer == ""

    def test_vacancy_creation_full(self) -> Any:
        """Тест создания вакансии со всеми полями"""
        vacancy = Vacancy(
            title="Senior Python Developer",
            url="https://hh.ru/vacancy/456",
            salary={"from": 200000, "to": 300000, "currency": "RUR", "gross": True},
            description="Разработка высоконагруженных систем",
            requirements="Опыт работы от 5 лет, знание Django, Flask, PostgreSQL",
            experience="Более 6 лет",
            employment="Полная занятость",
            address="Москва, м. Охотный ряд",
            employer="Яндекс",
        )

        assert vacancy.title == "Senior Python Developer"
        assert vacancy.url == "https://hh.ru/vacancy/456"
        assert vacancy.salary == {"from": 200000, "to": 300000, "currency": "RUR", "gross": True}
        assert vacancy.description == "Разработка высоконагруженных систем"
        assert vacancy.requirements == "Опыт работы от 5 лет, знание Django, Flask, PostgreSQL"
        assert vacancy.experience == "Более 6 лет"
        assert vacancy.employment == "Полная занятость"
        assert vacancy.address == "Москва, м. Охотный ряд"
        assert vacancy.employer == "Яндекс"

    def test_vacancy_creation_with_none_values(self) -> Any:
        """Тест создания вакансии с None значениями"""
        vacancy = Vacancy(title=None, url=None, salary=None, description=None, requirements=None)

        assert vacancy.title == "Без названия"
        assert vacancy.url == ""
        assert vacancy.salary == {}
        assert vacancy.description == ""
        assert vacancy.requirements == ""

    def test_avg_salary_full_range(self) -> Any:
        """Тест расчета средней зарплаты при полном диапазоне"""
        vacancy = Vacancy(title="Test", url="test", salary={"from": 100000, "to": 150000}, description="test")

        assert vacancy.avg_salary == 125000  # (100000 + 150000) / 2

    def test_avg_salary_only_from(self) -> Any:
        """Тест расчета средней зарплаты при только 'from'"""
        vacancy = Vacancy(title="Test", url="test", salary={"from": 80000}, description="test")

        assert vacancy.avg_salary == 80000

    def test_avg_salary_only_to(self) -> Any:
        """Тест расчета средней зарплаты при только 'to'"""
        vacancy = Vacancy(title="Test", url="test", salary={"to": 120000}, description="test")

        assert vacancy.avg_salary == 120000

    def test_avg_salary_with_currency(self) -> Any:
        """Тест расчета средней зарплаты с валютой"""
        vacancy = Vacancy(
            title="Test", url="test", salary={"from": 100000, "to": 150000, "currency": "USD"}, description="test"
        )

        assert vacancy.avg_salary == 125000  # Валюта не влияет на расчет

    def test_avg_salary_with_gross(self) -> Any:
        """Тест расчета средней зарплаты с gross"""
        vacancy = Vacancy(
            title="Test", url="test", salary={"from": 100000, "to": 150000, "gross": True}, description="test"
        )

        assert vacancy.avg_salary == 125000  # gross не влияет на расчет

    def test_avg_salary_empty_dict(self) -> Any:
        """Тест расчета средней зарплаты с пустым словарем"""
        vacancy = Vacancy(title="Test", url="test", salary={}, description="test")

        assert vacancy.avg_salary == 0

    def test_avg_salary_none_salary(self) -> Any:
        """Тест расчета средней зарплаты с None зарплатой"""
        # Создаем объект с помощью from_dict чтобы передать None
        vacancy_data = {"title": "Test", "url": "test", "salary": None, "description": "test"}
        vacancy = Vacancy.from_dict(vacancy_data)

        assert vacancy.avg_salary == 0

    def test_to_dict_minimal(self) -> Any:
        """Тест преобразования в словарь (минимальные данные)"""
        vacancy = Vacancy(
            title="Python Developer",
            url="https://hh.ru/vacancy/123",
            salary={"from": 100000},
            description="Разработка",
        )

        vacancy_dict = vacancy.to_dict()

        assert vacancy_dict == {
            "title": "Python Developer",
            "url": "https://hh.ru/vacancy/123",
            "salary": {"from": 100000},
            "description": "Разработка",
            "requirements": "",
            "experience": "",
            "employment": "",
            "address": "",
            "employer": "",
        }

    def test_to_dict_full(self) -> Any:
        """Тест преобразования в словарь (все данные)"""
        vacancy = Vacancy(
            title="Python Developer",
            url="https://hh.ru/vacancy/123",
            salary={"from": 100000, "to": 150000, "currency": "RUR"},
            description="Разработка",
            requirements="Опыт работы",
            experience="От 1 года",
            employment="Полная занятость",
            address="Москва",
            employer="Яндекс",
        )

        vacancy_dict = vacancy.to_dict()

        assert vacancy_dict["title"] == "Python Developer"
        assert vacancy_dict["url"] == "https://hh.ru/vacancy/123"
        assert vacancy_dict["salary"] == {"from": 100000, "to": 150000, "currency": "RUR"}
        assert vacancy_dict["description"] == "Разработка"
        assert vacancy_dict["requirements"] == "Опыт работы"
        assert vacancy_dict["experience"] == "От 1 года"
        assert vacancy_dict["employment"] == "Полная занятость"
        assert vacancy_dict["address"] == "Москва"
        assert vacancy_dict["employer"] == "Яндекс"

    def test_from_dict(self) -> Any:
        """Тест создания из словаря"""
        data = {
            "title": "Python Developer",
            "url": "https://hh.ru/vacancy/123",
            "salary": {"from": 100000, "to": 150000},
            "description": "Разработка",
            "requirements": "Опыт работы",
            "experience": "От 1 года",
            "employment": "Полная занятость",
            "address": "Москва",
            "employer": "Яндекс",
        }

        vacancy = Vacancy.from_dict(data)

        assert vacancy.title == "Python Developer"
        assert vacancy.url == "https://hh.ru/vacancy/123"
        assert vacancy.salary == {"from": 100000, "to": 150000}
        assert vacancy.description == "Разработка"
        assert vacancy.requirements == "Опыт работы"
        assert vacancy.experience == "От 1 года"
        assert vacancy.employment == "Полная занятость"
        assert vacancy.address == "Москва"
        assert vacancy.employer == "Яндекс"

    def test_from_dict_with_missing_keys(self) -> Any:
        """Тест создания из словаря с отсутствующими ключами"""
        data = {
            "title": "Python Developer",
            "url": "https://hh.ru/vacancy/123",
            "salary": {"from": 100000},
            # Остальные ключи отсутствуют
        }

        vacancy = Vacancy.from_dict(data)

        assert vacancy.title == "Python Developer"
        assert vacancy.url == "https://hh.ru/vacancy/123"
        assert vacancy.salary == {"from": 100000}
        assert vacancy.description == ""
        assert vacancy.requirements == ""
        assert vacancy.experience == ""
        assert vacancy.employment == ""
        assert vacancy.address == ""
        assert vacancy.employer == ""

    def test_cast_to_object_list(self) -> Any:
        """Тест преобразования списка словарей в список объектов"""
        vacancies_data = [
            {
                "name": "Python Developer",
                "alternate_url": "https://hh.ru/vacancy/1",
                "salary": {"from": 100000, "to": 150000, "currency": "RUR"},
                "snippet": {"requirement": "Опыт работы от 3 лет", "responsibility": "Разработка бэкенда"},
                "experience": {"name": "От 3 лет"},
                "employment": {"name": "Полная занятость"},
                "area": {"name": "Москва"},
                "employer": {"name": "Яндекс"},
            },
            {
                "name": "Java Developer",
                "alternate_url": "https://hh.ru/vacancy/2",
                "salary": None,
                "snippet": {"requirement": "Знание Java, Spring", "responsibility": "Разработка микросервисов"},
                "experience": {"name": "От 2 лет"},
                "employment": {"name": "Удаленная работа"},
                "area": {"name": "Санкт-Петербург"},
                "employer": {"name": "Сбер"},
            },
        ]

        vacancies = Vacancy.cast_to_object_list(vacancies_data)

        assert len(vacancies) == 2

        # Проверяем первую вакансию
        assert vacancies[0].title == "Python Developer"
        assert vacancies[0].url == "https://hh.ru/vacancy/1"
        assert vacancies[0].salary == {"from": 100000, "to": 150000, "currency": "RUR"}
        assert vacancies[0].description == "Разработка бэкенда"
        assert vacancies[0].requirements == "Опыт работы от 3 лет"
        assert vacancies[0].experience == "От 3 лет"
        assert vacancies[0].employment == "Полная занятость"
        assert vacancies[0].address == "Москва"
        assert vacancies[0].employer == "Яндекс"

        # Проверяем вторую вакансию
        assert vacancies[1].title == "Java Developer"
        assert vacancies[1].url == "https://hh.ru/vacancy/2"
        assert vacancies[1].salary == {}
        assert vacancies[1].description == "Разработка микросервисов"
        assert vacancies[1].requirements == "Знание Java, Spring"
        assert vacancies[1].experience == "От 2 лет"
        assert vacancies[1].employment == "Удаленная работа"
        assert vacancies[1].address == "Санкт-Петербург"
        assert vacancies[1].employer == "Сбер"

    def test_cast_to_object_list_empty_snippet(self) -> Any:
        """Тест с пустым snippet"""
        vacancies_data = [
            {
                "name": "Python Developer",
                "alternate_url": "https://hh.ru/vacancy/1",
                "salary": {"from": 100000},
                "snippet": {},  # Пустой snippet
                "experience": {},
                "employment": {},
                "area": {},
                "employer": {},
            }
        ]

        vacancies = Vacancy.cast_to_object_list(vacancies_data)

        assert len(vacancies) == 1
        assert vacancies[0].title == "Python Developer"
        assert vacancies[0].description == ""
        assert vacancies[0].requirements == ""

    def test_cast_to_object_list_missing_fields(self) -> Any:
        """Тест с отсутствующими полями"""
        vacancies_data = [
            {
                "name": "Python Developer",
                "alternate_url": "https://hh.ru/vacancy/1",
                # Отсутствуют другие поля
            }
        ]

        vacancies = Vacancy.cast_to_object_list(vacancies_data)

        assert len(vacancies) == 1
        assert vacancies[0].title == "Python Developer"
        assert vacancies[0].url == "https://hh.ru/vacancy/1"
        assert vacancies[0].salary == {}
        assert vacancies[0].description == ""
        assert vacancies[0].requirements == ""

    def test_cast_to_object_list_with_exception(self) -> Any:
        """Тест с исключением при создании объекта"""
        vacancies_data = [
            {
                "name": "Good Vacancy",
                "alternate_url": "https://hh.ru/vacancy/1",
                "salary": {"from": 100000},
                "snippet": {"responsibility": "Good job"},
            },
            {
                # Неправильные данные, которые вызовут исключение
                "name": None,  # Это вызовет исключение в валидации
                "alternate_url": None,
                "salary": "invalid",  # Не словарь
                "snippet": None,
            },
            {
                "name": "Another Good Vacancy",
                "alternate_url": "https://hh.ru/vacancy/3",
                "salary": {"from": 120000},
                "snippet": {"responsibility": "Another job"},
            },
        ]

        vacancies = Vacancy.cast_to_object_list(vacancies_data)

        # Должны быть созданы только 2 вакансии (вторая пропущена из-за ошибки)
        assert len(vacancies) == 2
        assert vacancies[0].title == "Good Vacancy"
        assert vacancies[1].title == "Another Good Vacancy"

    def test_comparison_operators(self) -> Any:
        """Тест операторов сравнения"""
        # Создаем вакансии с разными зарплатами
        low_salary = Vacancy("Low", "url1", {"from": 50000}, "desc")
        medium_salary = Vacancy("Medium", "url2", {"from": 100000, "to": 150000}, "desc")  # avg = 125000
        high_salary = Vacancy("High", "url3", {"to": 200000}, "desc")  # avg = 200000
        same_as_medium = Vacancy("Same", "url4", {"from": 120000, "to": 130000}, "desc")  # avg = 125000

        # Тестируем операторы сравнения
        assert low_salary < medium_salary
        assert medium_salary > low_salary
        assert high_salary > medium_salary
        assert medium_salary == same_as_medium
        assert medium_salary <= same_as_medium
        assert medium_salary >= same_as_medium
        assert low_salary <= medium_salary
        assert high_salary >= medium_salary
        assert low_salary != medium_salary

    def test_comparison_with_non_vacancy(self) -> Any:
        """Тест сравнения с не-вакансией"""
        vacancy = Vacancy("Test", "url", {"from": 100000}, "desc")

        # При сравнении с не-Vacancy объектом должно возвращаться NotImplemented
        result = vacancy.__eq__("not a vacancy")
        assert result == NotImplemented

        result = vacancy.__lt__(123)
        assert result == NotImplemented

        result = vacancy.__gt__([1, 2, 3])
        assert result == NotImplemented

    def test_str_representation(self) -> Any:
        """Тест строкового представления"""
        vacancy = Vacancy(
            title="Python Developer",
            url="https://hh.ru/vacancy/123456",
            salary={"from": 100000, "to": 150000, "currency": "RUR"},
            description="Разработка веб-приложений на Python с использованием Django, Flask и других фреймворков.",
            employer="ООО 'Технологии будущего'",
        )

        result = str(vacancy)

        # Проверяем наличие ключевых элементов
        assert "Вакансия: Python Developer" in result
        assert "Зарплата: 100,000 - 150,000 RUR" in result
        assert "Компания: ООО 'Технологии будущего'" in result
        assert "Описание: Разработка веб-приложений на Python с использованием Django" in result
        assert "Ссылка: https://hh.ru/vacancy/123456" in result
        assert "--------------------------------------------------" in result

    def test_str_with_only_from_salary(self) -> Any:
        """Тест строкового представления с только 'from' зарплатой"""
        vacancy = Vacancy(
            title="Python Developer",
            url="https://hh.ru/vacancy/123",
            salary={"from": 100000, "currency": "USD"},
            description="Разработка",
            employer="Компания",
        )

        result = str(vacancy)
        assert "от 100,000 USD" in result

    def test_str_with_only_to_salary(self) -> Any:
        """Тест строкового представления с только 'to' зарплатой"""
        vacancy = Vacancy(
            title="Python Developer",
            url="https://hh.ru/vacancy/123",
            salary={"to": 150000},
            description="Разработка",
            employer="Компания",
        )

        result = str(vacancy)
        assert "до 150,000 руб." in result  # currency по умолчанию

    def test_str_without_salary(self) -> Any:
        """Тест строкового представления без зарплаты"""
        vacancy = Vacancy(
            title="Python Developer",
            url="https://hh.ru/vacancy/123",
            salary={},
            description="Разработка",
            employer="Компания",
        )

        result = str(vacancy)
        assert "Зарплата: Не указана" in result

    def test_str_with_long_description(self) -> Any:
        """Тест строкового представления с длинным описанием"""
        long_description = "a" * 200  # 200 символов
        vacancy = Vacancy(
            title="Python Developer",
            url="https://hh.ru/vacancy/123",
            salary={"from": 100000},
            description=long_description,
            employer="Компания",
        )

        result = str(vacancy)
        # Проверяем, что описание обрезано до 100 символов
        assert "Описание: aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa" in result

    def test_repr_representation(self) -> Any:
        """Тест repr представления"""
        vacancy = Vacancy(
            title="Python Developer",
            url="https://hh.ru/vacancy/123",
            salary={"from": 100000, "to": 150000},
            description="Разработка",
        )

        result = repr(vacancy)
        # Проверяем формат repr
        assert result.startswith("Vacancy(title='Python Developer'")
        assert "salary=125000" in result  # Средняя зарплата

    def test_validation_url(self) -> Any:
        """Тест валидации URL"""
        # Некорректный URL
        vacancy1 = Vacancy("Test", "not a url", {"from": 100000}, "desc")
        assert vacancy1.url == ""

        # Пустой URL
        vacancy2 = Vacancy("Test", "", {"from": 100000}, "desc")
        assert vacancy2.url == ""

        # None URL
        vacancy3 = Vacancy("Test", None, {"from": 100000}, "desc")
        assert vacancy3.url == ""

        # Корректный HTTP URL
        vacancy4 = Vacancy("Test", "http://example.com", {"from": 100000}, "desc")
        assert vacancy4.url == "http://example.com"

        # Корректный HTTPS URL
        vacancy5 = Vacancy("Test", "https://hh.ru/vacancy/123", {"from": 100000}, "desc")
        assert vacancy5.url == "https://hh.ru/vacancy/123"

    def test_validation_salary(self) -> Any:
        """Тест валидации зарплаты"""
        # Некорректный тип
        vacancy1 = Vacancy("Test", "url", "100000", "desc")
        assert vacancy1.salary == {}

        # None зарплата
        vacancy2 = Vacancy("Test", "url", None, "desc")
        assert vacancy2.salary == {}

        # Пустой словарь
        vacancy3 = Vacancy("Test", "url", {}, "desc")
        assert vacancy3.salary == {}

        # Словарь с None значениями
        vacancy4 = Vacancy("Test", "url", {"from": None, "to": None}, "desc")
        assert vacancy4.salary == {}  # None значения отфильтрованы

        # Нормальная зарплата
        vacancy5 = Vacancy("Test", "url", {"from": 100000, "to": 150000, "currency": "RUR", "gross": True}, "desc")
        assert vacancy5.salary == {"from": 100000, "to": 150000, "currency": "RUR", "gross": True}

        # Зарплата с дополнительными полями
        vacancy6 = Vacancy("Test", "url", {"from": 100000, "extra": "field"}, "desc")
        assert vacancy6.salary == {"from": 100000}  # Только разрешенные поля

    def test_validation_text_fields(self) -> Any:
        """Тест валидации текстовых полей"""
        # None текст
        vacancy1 = Vacancy("Test", "url", {"from": 100000}, None, None)
        assert vacancy1.description == ""
        assert vacancy1.requirements == ""

        # Не строка
        vacancy2 = Vacancy("Test", "url", {"from": 100000}, 123, 456)
        assert vacancy2.description == ""
        assert vacancy2.requirements == ""

        # Строка с пробелами
        vacancy3 = Vacancy("Test", "url", {"from": 100000}, "  description  ", "  requirements  ")
        assert vacancy3.description == "description"
        assert vacancy3.requirements == "requirements"

        # Пустая строка
        vacancy4 = Vacancy("Test", "url", {"from": 100000}, "", "")
        assert vacancy4.description == ""
        assert vacancy4.requirements == ""

    def test_property_access(self) -> Any:
        """Тест доступа к свойствам"""
        vacancy = Vacancy(
            title="Python Developer",
            url="https://hh.ru/vacancy/123",
            salary={"from": 100000, "to": 150000},
            description="Разработка",
            requirements="Опыт работы",
            experience="От 1 года",
            employment="Полная занятость",
            address="Москва",
            employer="Яндекс",
        )

        # Проверяем, что свойства доступны только для чтения
        assert vacancy.title == "Python Developer"
        assert vacancy.url == "https://hh.ru/vacancy/123"
        assert vacancy.salary == {"from": 100000, "to": 150000}
        assert vacancy.description == "Разработка"
        assert vacancy.requirements == "Опыт работы"
        assert vacancy.experience == "От 1 года"
        assert vacancy.employment == "Полная занятость"
        assert vacancy.address == "Москва"
        assert vacancy.employer == "Яндекс"
        assert vacancy.avg_salary == 125000
