import pytest
import data

class TestBooksCollector:

    @pytest.mark.parametrize('books_name',[[data.book1],[data.book1, data.book2]])
    def test_add_new_book_success(self, collector, books_name):
        for book in books_name:
            collector.add_new_book(book)
        for book in books_name:
            assert book in collector.books_genre


    @pytest.mark.parametrize('book_name',[data.book_length_more_40, ''])
    def test_add_new_book_check_name_length_fail(self, collector, book_name):
        collector.add_new_book(book_name)

        assert book_name not in collector.books_genre


    def test_set_book_genre_add_genre_success(self, collector):
        collector.add_new_book(data.book1)
        collector.set_book_genre(data.book1, data.genre1)

        assert collector.books_genre[data.book1] == data.genre1


    def test_set_book_genre_add_nonexistent_genre_fail(self, collector):
        collector.add_new_book(data.book1)
        collector.set_book_genre(data.book1, data.nonexistent_genre)

        assert collector.books_genre[data.book1] == ''


    def test_get_book_genre_success(self, collector):
        collector.add_new_book(data.book1)
        collector.set_book_genre(data.book1, data.genre1)

        assert collector.get_book_genre(data.book1) == data.genre1


    @pytest.mark.parametrize('books_name, books_genre', [[[data.book1, data.genre1], [data.book2, data.genre1]]])
    def test_get_books_with_specific_genre_success(self, collector, books_name, books_genre):
        for book, genre in (books_name, books_genre):
            collector.add_new_book(book)
            collector.set_book_genre(book, genre)
        for book, genre in (books_name, books_genre):
            assert book in collector.get_books_with_specific_genre(data.genre1)


    def test_get_books_with_specific_genre_fail(self, collector):
        collector.add_new_book(data.book2)
        collector.set_book_genre(data.book2, data.genre1)

        assert data.book2 not in collector.get_books_with_specific_genre(data.genre2)


    def test_get_books_genre_success(self, collector):
        collector.add_new_book(data.book1)
        collector.add_new_book(data.book3)
        collector.set_book_genre(data.book3, data.genre1)

        assert collector.get_books_genre() == {
            data.book1: '',
            data.book3: data.genre1
        }


    def test_get_books_for_children_success(self, collector):
        collector.add_new_book(data.book3)
        collector.set_book_genre(data.book3, data.genre1)

        assert data.book3 in collector.get_books_for_children()


    def test_get_books_for_children_fail(self, collector):
        collector.add_new_book(data.book2)
        collector.set_book_genre(data.book2, data.genre_age_rating)

        assert data.book2 not in collector.get_books_for_children()


    @pytest.mark.parametrize('books_name',[[data.book1],[data.book1, data.book2]])
    def test_add_book_in_favorites_success(self, collector, books_name):
        for book in books_name:
            collector.add_new_book(book)
            collector.add_book_in_favorites(book)
        for book in books_name:
            assert book in collector.favorites


    @pytest.mark.parametrize('books_name', [[data.book1, data.book1, data.book1]])
    def test_add_book_in_favorites_add_same_book_fail(self, collector, books_name):
        for book in books_name:
            collector.add_new_book(book)
            collector.add_book_in_favorites(book)

        assert len(collector.favorites) == 1


    def test_delete_book_from_favorites_success(self, collector):
        collector.add_new_book(data.book1)
        collector.add_book_in_favorites(data.book1)
        collector.delete_book_from_favorites(data.book1)

        assert data.book1 not in collector.favorites


    @pytest.mark.parametrize('books_name', [[data.book1], [data.book1, data.book2, data.book3]])
    def test_get_list_of_favorites_books_success(self, collector, books_name):
        for book in books_name:
            collector.add_new_book(book)
            collector.add_book_in_favorites(book)
        for book in books_name:
            assert book in collector.get_list_of_favorites_books()
