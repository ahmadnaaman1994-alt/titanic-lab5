import pandas as pd  # noqa: F401


def calculate_gender_stats(data, survival_status, output_format='count'):
    """
    Расчет статистики по полу в зависимости от статуса выживания
    (та же логика, что и в вашем исходном коде)
    """
    survived_data = data[data['Survived'] == survival_status]

    men_count = len(survived_data[survived_data['Sex'] == 'male'])
    women_count = len(survived_data[survived_data['Sex'] == 'female'])
    total_count = len(survived_data)

    if output_format == 'percentage' and total_count > 0:
        men_percentage = (men_count / total_count) * 100
        women_percentage = (women_count / total_count) * 100
        return {
            'men': men_percentage,
            'women': women_percentage,
            'total': total_count
        }
    else:
        return {
            'men': men_count,
            'women': women_count,
            'total': total_count
        }
