from typing import Any

from src.api import HeadHunterAPI
from src.file_handler import JSONSaver
from src.utils import filter_vacancies, get_top_vacancies, get_vacancies_by_salary, print_vacancies, sort_vacancies
from src.vacancy import Vacancy


def user_interaction() -> Any:
    """Функция для взаимодействия с пользователем"""
    print("=" * 60)
    print("ПОИСК ВАКАНСИЙ НА HH.RU")
    print("=" * 60)

    # Ввод параметров поиска
    search_query = input("Введите поисковый запрос (например, 'Python разработчик'): ").strip()
    if not search_query:
        print("✗ Поисковый запрос не может быть пустым")
        return

    try:
        top_n = int(input("Введите количество вакансий для вывода в топ N: ").strip())
        if top_n <= 0:
            print("✗ Количество должно быть положительным числом")
            return
    except ValueError:
        print("✗ Некорректный ввод количества вакансий")
        return

    filter_words_input = input("Введите ключевые слова для фильтрации вакансий (через пробел): ").strip()
    filter_words = filter_words_input.split() if filter_words_input else []

    salary_range = input("Введите диапазон зарплат (например: 100000-150000): ").strip()

    print("\nИдет поиск вакансий...")

    # Получение вакансий с HH
    hh_api = HeadHunterAPI()
    hh_api.connect()  # Проверяем подключение

    hh_vacancies_data = hh_api.get_vacancies(search_query, per_page=50)

    if not hh_vacancies_data:
        print("✗ По вашему запросу вакансий не найдено")
        return

    # Преобразование в объекты Vacancy
    vacancies_list = Vacancy.cast_to_object_list(hh_vacancies_data)
    print(f"\n✓ Найдено {len(vacancies_list)} вакансий на hh.ru")

    # Сохранение в файл
    json_saver = JSONSaver()

    # Добавляем все найденные вакансии
    json_saver.add_vacancies(vacancies_list)

    # Фильтрация по ключевым словам
    filtered_vacancies = filter_vacancies(vacancies_list, filter_words)
    print(f"✓ После фильтрации по ключевым словам осталось {len(filtered_vacancies)} вакансий")

    # Фильтрация по зарплате
    ranged_vacancies = get_vacancies_by_salary(filtered_vacancies, salary_range)
    print(f"✓ После фильтрации по зарплате осталось {len(ranged_vacancies)} вакансий")

    # Сортировка
    sorted_vacancies = sort_vacancies(ranged_vacancies)

    # Получение топ N
    top_vacancies = get_top_vacancies(sorted_vacancies, top_n)

    # Вывод результатов
    print_vacancies(top_vacancies)

    # Дополнительные функции
    while True:
        print("\n" + "=" * 60)
        print("ДОПОЛНИТЕЛЬНЫЕ ВОЗМОЖНОСТИ:")
        print("1. Поиск по ключевому слову в сохраненных вакансиях")
        print("2. Вывод всех сохраненных вакансий")
        print("3. Очистить файл с вакансиями")
        print("4. Выйти из программы")

        choice = input("\nВыберите действие (1-4): ").strip()

        if choice == "1":
            keyword = input("Введите ключевое слово для поиска: ").strip()
            if keyword:
                results = json_saver.get_vacancies({"keyword": keyword})
                if results:
                    print(f"\n✓ Найдено {len(results)} вакансий по ключевому слову '{keyword}':")
                    for i, item in enumerate(results, 1):
                        print(f"\n{i}. {item.get('title')}")
                        salary = item.get("salary", {})
                        if salary:
                            salary_str = (
                                f"{salary.get('from', '')}-{salary.get('to', '')} {salary.get('currency', 'руб.')}"
                            )
                        else:
                            salary_str = "Не указана"
                        print(f"   Зарплата: {salary_str}")
                        print(f"   Описание: {item.get('description', '')[:100]}...")
                else:
                    print("✗ Вакансий по данному ключевому слову не найдено")

        elif choice == "2":
            all_vacancies = json_saver.get_vacancies(None)
            if all_vacancies:
                print(f"\n✓ Всего сохранено {len(all_vacancies)} вакансий:")
                for i, item in enumerate(all_vacancies, 1):
                    print(f"{i}. {item.get('title')} - {item.get('employer', 'Не указан')}")
            else:
                print("✗ В файле нет сохраненных вакансий")

        elif choice == "3":
            json_saver.clear_file()

        elif choice == "4":
            print("До свидания!")
            break

        else:
            print("✗ Некорректный выбор. Попробуйте снова.")


if __name__ == "__main__":
    user_interaction()
