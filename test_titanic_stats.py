import pandas as pd  # noqa: F401
from titanic_stats import calculate_gender_stats


def test_count_survived_men_women():
    """Тест подсчета выживших мужчин и женщин"""
    test_data = pd.DataFrame({
        'Survived': [1, 1, 0, 1, 0, 1],
        'Sex': ['male', 'female', 'male', 'female', 'male', 'female']
    })

    result = calculate_gender_stats(test_data, 1, 'count')
    assert result['men'] == 1
    assert result['women'] == 3
    assert result['total'] == 4


def test_percentage_victims():
    """Тест расчета процентов погибших"""
    test_data = pd.DataFrame({
        'Survived': [0, 0, 0, 0],
        'Sex': ['male', 'male', 'female', 'female']
    })

    result = calculate_gender_stats(test_data, 0, 'percentage')
    assert result['men'] == 50.0
    assert result['women'] == 50.0
    assert result['total'] == 4


def test_no_survivors():
    """Тест случая отсутствия выживших"""
    test_data = pd.DataFrame({
        'Survived': [0, 0, 0],
        'Sex': ['male', 'female', 'male']
    })

    result = calculate_gender_stats(test_data, 1, 'count')
    assert result['men'] == 0
    assert result['women'] == 0
    assert result['total'] == 0


def test_empty_data():
    """Тест обработки пустых данных"""
    empty_data = pd.DataFrame({
        'Survived': [],
        'Sex': []
    })

    result = calculate_gender_stats(empty_data, 1, 'percentage')
    assert result['men'] == 0
    assert result['women'] == 0
    assert result['total'] == 0
