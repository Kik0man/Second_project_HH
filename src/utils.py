def filter_vacancies(vacancies: list, filter_words: list[str]) -> list:
    """
    Фильтрация вакансий по ключевым словам

    Args:
        vacancies: Список вакансий
        filter_words: Список ключевых слов

    Returns:
        Отфильтрованный список вакансий
    """
    if not filter_words:
        return vacancies

    filtered = []
    for vacancy in vacancies:
        vacancy_text = (vacancy.title + " " + vacancy.description + " " + vacancy.requirements).lower()

        if all(word.lower() in vacancy_text for word in filter_words):
            filtered.append(vacancy)

    return filtered


def sort_vacancies(vacancies: list) -> list:
    """
    Сортировка вакансий по зарплате (по убыванию)

    Args:
        vacancies: Список вакансий

    Returns:
        Отсортированный список вакансий
    """
    return sorted(vacancies, key=lambda x: x.avg_salary, reverse=True)


def get_top_vacancies(vacancies: list, top_n: int) -> list:
    """
    Получение топ N вакансий

    Args:
        vacancies: Список вакансий
        top_n: Количество вакансий для вывода

    Returns:
        Список топ N вакансий
    """
    return vacancies[:top_n]


def get_vacancies_by_salary(vacancies: list, salary_range: str) -> list:
    """
    Фильтрация вакансий по диапазону зарплат

    Args:
        vacancies: Список вакансий
        salary_range: Диапазон зарплат

    Returns:
        Отфильтрованный список вакансий
    """
    if not salary_range:
        return vacancies

    try:
        if "-" in salary_range:
            min_salary, max_salary = map(int, salary_range.split("-"))
        else:
            min_salary = int(salary_range)
            max_salary = int("inf")

        filtered = []
        for vacancy in vacancies:
            avg_salary = vacancy.avg_salary
            if min_salary <= avg_salary <= max_salary:
                filtered.append(vacancy)

        return filtered
    except ValueError:
        print("Некорректный формат диапазона зарплат")
        return vacancies


def print_vacancies(vacancies: list) -> None:
    """
    Вывод вакансий в консоль

    Args:
        vacancies: Список вакансий для вывода
    """
    if not vacancies:
        print("✗ Вакансии не найдены")
        return

    print(f"\n✓ Найдено {len(vacancies)} вакансий:")
    print("=" * 80)

    for i, vacancy in enumerate(vacancies, 1):
        print(f"\n{i}. {vacancy}")
