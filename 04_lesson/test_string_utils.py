import pytest
from string_utils import StringUtils

string_utils = StringUtils()


# Принимает на вход текст, делает первую букву заглавной и возвращает этот же текст
# Пример: `capitilize("skypro") -> "Skypro"`

# Позитивная проверка:
@pytest.mark.parametrize("input_str, expected", [
    ("skypro", "Skypro"),
    ("hello world", "Hello world"),
    ("python", "Python"),
])
def test_capitalize_positive(input_str, expected):
    assert string_utils.capitalize(input_str) == expected

# Негативная проверка:
@pytest.mark.parametrize("input_str, expected", [
    ("123abc", "123abc"),
    ("", ""),
    ("   ", "   "),
])
def test_capitalize_negative(input_str, expected):
    assert string_utils.capitalize(input_str) == expected


# Принимает на вход текст и удаляет пробелы в начале, если они есть
# Пример: `trim("   skypro") -> "skypro"`

# Позитивная проверка:
@pytest.mark.parametrize("input_data, expected_result",[
    ("     skypro", "skypro"),
    ("hello", "hello"),
    ("   with spaces", "with spaces"),
    ("", "")
])
def test_trim_positive(input_data, expected_result):
    assert string_utils.trim(input_data) == expected_result

# Негативная проверка:
@pytest.mark.parametrize("invalid_input", [
    (123),
    (True),
    (["string"]),
])
def test_trim_negative(invalid_input):
    with pytest.raises(AttributeError):
        string_utils.trim(invalid_input)


# Возвращает `True`, если строка содержит искомый символ и `False` - если нет
# Параметры:
#             `string` - строка для обработки
#             `symbol` - искомый символ
# Пример 1: `contains("SkyPro", "S") -> True`
# Пример 2: `contains("SkyPro", "U") -> False`

# Позитивная проверка:
@pytest.mark.parametrize("string, symbol, expected", [
  ("SkyPro", "P", True),
  ("SkyPro", "Z", False)
])
def test_contains_positive(string, symbol, expected):
    assert string_utils.contains(string, symbol) == expected


# Удаляет все подстроки из переданной строки
# Параметры:
#             `string` - строка для обработки
#             `symbol` - искомый символ для удаления
# Пример 1: `delete_symbol("SkyPro", "k") -> "SyPro"`
# Пример 2: `delete_symbol("SkyPro", "Pro") -> "Sky"`

@pytest.mark.parametrize("string, symbol, expected", [
  ("SkyPro", "k", "SyPro"),
  ("SkyPro", "Pro", "Sky")
])
def test_delete_symbol_positive(string, symbol, expected):
    assert string_utils.delete_symbol(string, symbol) == expected