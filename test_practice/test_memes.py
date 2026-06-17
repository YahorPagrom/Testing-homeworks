import pytest

from mems import MemeCollection

@pytest.fixture
def empty_collection():
    return MemeCollection()

@pytest.fixture
def memes_collection():
    collection = MemeCollection()
    collection.add_meme('Meme1', 'Video', '3')
    collection.add_meme('Meme2', 'Video', '8')
    collection.add_meme('Meme3', 'Song', '23')
    return collection

@pytest.mark.parametrize(
    "title, category, likes, expected",
    [
        (123, "Video", "10", "title should be a string"),
        ("", "Video", "10", "title should not be empty"),
        ("Meme", 123, "10", "category should be a string"),
        ("Meme", "", "10", "category should not be empty"),
        ("Meme", "Video", 10, "likes should be a string"),
        ("Meme", "Video", "", "likes should not be empty"),
        ("Meme", "Video", "ghgh", "likes should be a string with a number"),
    ]
)

def test_validate_meme_data(title, category, likes, expected):
    collection = MemeCollection()
    filled_collection = collection.add_meme(title, category, likes)
    assert filled_collection == expected

def test_empty_collection(empty_collection):
    assert empty_collection.memes == [], 'Memes collection is not emptyy'

def test_memes_collection(memes_collection):
    assert memes_collection.memes != [], 'Memes collection is empty'

def test_add_memes_collection(memes_collection):
    current_length = len(memes_collection.memes)
    title, category, likes = 'testMeme', 'Video', '57'
    memes_collection.add_meme(title, category, likes)
    assert memes_collection.memes != [], 'Memes collection is empty'
    assert len(memes_collection.memes) > current_length, 'Memes collection is not changed'
    assert memes_collection.memes[-1]['title'] == title, 'Title value is not changed'
    assert memes_collection.memes[-1]['category'] == category, 'Category value is not changed'
    assert memes_collection.memes[-1]['likes'] == likes, 'Likes value is not changed'

def test_get_most_popular_meme(memes_collection):
    #Тест находит ошибку в коде (метод находит самый НЕпопулярный мем)
    assert memes_collection.get_most_popular() == max(memes_collection.memes, key=lambda meme: int(meme["likes"])), \
        'The method finds not maximal number of likes'

def test_clear_memes(memes_collection):
    #Тест падает т.к в методе используется pop(), который удаляет только последний элемент, а должен быть clear()
    memes_collection.clear()
    assert memes_collection.memes == [], 'Memes were not cleared'

def test_get_by_category_exist(memes_collection):
    #В методе допущена ошибка - тайтл сравнивается с категорией, тест соответственно всегда падает
    category = memes_collection.get_by_category('Video')
    assert category != [], 'Such category does not exist'

def test_get_by_category_does_not_exist(memes_collection):
    category = memes_collection.get_by_category('Song')
    assert category == [], 'Such category exists'

def test_get_most_popular_null_memes(empty_collection):
    assert empty_collection.get_most_popular() is None, 'Memes were found'

def test_get_most_popular_different_likes():
    collection = MemeCollection()
    collection.add_meme('Meme1', 'Video', '5')
    collection.add_meme('Meme2', 'Video', '10')
    collection.add_meme('Meme3', 'Video', '7')
    assert collection.get_most_popular() == {
        'title': 'Meme2',
        'category': 'Video',
        'likes': '10'
    }, 'Meme with wrong number of likes was found'

def test_get_most_popular_same_likes():
    collection = MemeCollection()
    collection.add_meme('Meme1', 'Video', '7')
    collection.add_meme('Meme2', 'Song', '7')
    collection.add_meme('Meme3', 'Gif', '7')
    assert collection.get_most_popular() == {
        'title': 'Meme1',
        'category': 'Video',
        'likes': '7'
    }, 'Memes are with different likes'
