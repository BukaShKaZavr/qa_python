# BooksCollector · первые юнит-тесты на pytest

Проверяю добавление книг, фильтрацию по жанрам, возрастные ограничения и избранное. Учился выделять подготовку данных в фикстуру и проверять несколько вариантов одним тестом.

[Исходная работа · PR #9](https://github.com/BukaShKaZavr/qa_python/pull/9)

## Запуск

Python 3.12. Выполни команды из корня проекта в активированном виртуальном окружении.

```sh
python -m pip install -r requirements.txt
python -m pytest -q
```

Команда запускает 18 кейсов. Настройки pytest позволяют оставить исходное имя `tests.py`.

## Список тестовых методов
### test_add_new_book_success
Проверка add_new_book  
Позитивный тест на добавление книги в словарь

### test_add_new_book_check_name_length_fail
Проверка add_new_book  
Негативный тест на добавление книги, в названии которой болбше 40-ка или 0 символов

### test_set_book_genre_add_genre_success
Проверка set_book_genre  
Позитивный тест присвоения жанра книге

### test_set_book_genre_add_nonexistent_genre_fail
Проверка set_book_genre  
Негативный тест присвоения жанра, которого нет в списке "genre"

### test_get_book_genre_success
Проверка get_book_genre  
Позитивный тест вывода жанра книги по ее названию

### test_get_books_with_specific_genre_success
Проверка метода get_books_with_specific_genre  
Позитивный тест вывода списка книг с определенным жанром

### test_get_books_with_specific_genre_fail
Проверка метода get_books_with_specific_genre  
Негативный тест вывода списка книг по жанру, которого нет в словаре

### test_get_books_genre_success
Проверка метода get_books_genre  
Позитивный тест вывода содержимого словаря books_genre

### test_get_books_for_children_success
Проверка метода get_books_for_children  
Позитивный тест возвращения книги с подходящим для жанром

### test_get_books_for_children_fail
Проверка метода get_books_for_children  
Негативный тест возвращения книги с неподходящим для детей жанром

### test_add_book_in_favorites_success
Проверка метода add_book_in_favorites  
Позитивный тест на добавление кники в список favorites

### test_add_book_in_favorites_add_same_book_fail
Проверка метода add_book_in_favorites  
Негативный тест на добавление одной и той же книги

### test_delete_book_from_favorites_success
Проверка метода delete_book_from_favorites  
Позитивный тест на удаление книги из списка favorites

### test_get_list_of_favorites_books_success
Проверка метода get_list_of_favorites_books  
Позитивный тест на проверку наличия книги в списке при вызове метода get_list_of_favorites_books
