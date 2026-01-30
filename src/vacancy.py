from __future__ import annotations

import re
from typing import Any


class Vacancy:
    """Класс для работы с вакансиями"""

    def __init__(
        self,
        title: str,
        url: str,
        salary: dict[str, Any],
        description: str,
        requirements: str = "",
        experience: str = "",
        employment: str = "",
        address: str = "",
        employer: str = "",
    ):
        """Инициализация вакансии"""
        self.title = self._validate_title(title)
        self.url = self._validate_url(url)
        self.salary = self._validate_salary(salary)
        self.description = self._validate_text(description)
        self.requirements = self._validate_text(requirements)
        self.experience = experience
        self.employment = employment
        self.address = address
        self.employer = employer

    def _validate_title(self, title: str) -> str:
        """Проверка названия вакансии"""
        if not title or not isinstance(title, str):
            return "Без названия"
        return title.strip()

    def _validate_url(self, url: str) -> str:
        """Проверка URL"""
        if not url or not isinstance(url, str):
            return ""
        url_pattern = r"https?://(?:[-\w.]|(?:%[\da-fA-F]{2}))+"
        if re.match(url_pattern, url):
            return url
        return ""

    def _validate_salary(self, salary: dict[str, Any]) -> dict[str, Any]:
        """Проверка зарплаты"""
        if not salary or not isinstance(salary, dict):
            return {}

        validated_salary = {}
        for key in ["from", "to", "currency", "gross"]:
            if key in salary and salary[key] is not None:
                validated_salary[key] = salary[key]

        return validated_salary

    def _validate_text(self, text: str) -> str:
        """Проверка текстовых полей"""
        if not text or not isinstance(text, str):
            return ""
        return text.strip()

    @property
    def avg_salary(self) -> Any:
        """Средняя зарплата"""
        if not self.salary:
            return 0

        from_salary = self.salary.get("from")
        to_salary = self.salary.get("to")

        if from_salary and to_salary:
            return (from_salary + to_salary) // 2
        elif from_salary:
            return from_salary
        elif to_salary:
            return to_salary
        return 0

    def to_dict(self) -> dict[str, Any]:
        """Преобразование в словарь"""
        return {
            "title": self.title,
            "url": self.url,
            "salary": self.salary,
            "description": self.description,
            "requirements": self.requirements,
            "experience": self.experience,
            "employment": self.employment,
            "address": self.address,
            "employer": self.employer,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Vacancy:
        """Создание из словаря"""
        return cls(
            title=data.get("title", ""),
            url=data.get("url", ""),
            salary=data.get("salary", {}),
            description=data.get("description", ""),
            requirements=data.get("requirements", ""),
            experience=data.get("experience", ""),
            employment=data.get("employment", ""),
            address=data.get("address", ""),
            employer=data.get("employer", ""),
        )

    @classmethod
    def cast_to_object_list(cls, vacancies_data: list[dict[str, Any]]) -> list[Vacancy]:
        """Преобразование списка словарей в список объектов"""
        vacancies = []
        for data in vacancies_data:
            try:
                salary_data = data.get("salary")
                if salary_data:
                    salary = {
                        "from": salary_data.get("from"),
                        "to": salary_data.get("to"),
                        "currency": salary_data.get("currency"),
                        "gross": salary_data.get("gross"),
                    }
                else:
                    salary = {}

                vacancy = cls(
                    title=data.get("name", ""),
                    url=data.get("alternate_url", ""),
                    salary=salary,
                    description=data.get("snippet", {}).get("responsibility", ""),
                    requirements=data.get("snippet", {}).get("requirement", ""),
                    experience=data.get("experience", {}).get("name", ""),
                    employment=data.get("employment", {}).get("name", ""),
                    address=data.get("area", {}).get("name", ""),
                    employer=data.get("employer", {}).get("name", ""),
                )
                vacancies.append(vacancy)
            except Exception as e:
                print(f"Ошибка при создании вакансии: {e}")
                continue

        return vacancies

    # Методы сравнения
    def __eq__(self, other: object) -> Any:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.avg_salary == other.avg_salary

    def __lt__(self, other: Vacancy) -> Any:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.avg_salary < other.avg_salary

    def __le__(self, other: Vacancy) -> Any:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.avg_salary <= other.avg_salary

    def __gt__(self, other: Vacancy) -> Any:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.avg_salary > other.avg_salary

    def __ge__(self, other: Vacancy) -> Any:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.avg_salary >= other.avg_salary

    def __str__(self) -> str:
        """Красивый вывод вакансии"""
        salary_str = "Не указана"
        if self.salary:
            from_salary = self.salary.get("from")
            to_salary = self.salary.get("to")
            currency = self.salary.get("currency", "руб.")

            if from_salary and to_salary:
                salary_str = f"{from_salary:,} - {to_salary:,} {currency}"
            elif from_salary:
                salary_str = f"от {from_salary:,} {currency}"
            elif to_salary:
                salary_str = f"до {to_salary:,} {currency}"

        return (
            f"Вакансия: {self.title}\n"
            f"Зарплата: {salary_str}\n"
            f"Компания: {self.employer}\n"
            f"Описание: {self.description[:100]}...\n"
            f"Ссылка: {self.url}\n"
            f"{'-' * 50}"
        )

    def __repr__(self) -> str:
        return f"Vacancy(title='{self.title}', salary={self.avg_salary})"
