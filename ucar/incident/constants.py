class IncidentStatusConstant:
    """
    Константы для статусов инцидентов
    """
    NEW = 0
    IN_PROGRESS = 1
    RESOLVED = 2
    CLOSED = 3

    CHOICES = (
        (NEW, 'Новый'),
        (IN_PROGRESS, 'В работе'),
        (RESOLVED, 'Решен'),
        (CLOSED, 'Закрыт'),
    )


class IncidentSourceConstant:
    """
    Константы для источника инцидента
    """
    OPERATOR = 0
    MONITORING = 1
    PARTNER = 2

    CHOICES = (
        (OPERATOR, 'Оператор'),
        (MONITORING, 'Мониторинг'),
        (PARTNER, 'Партнер'),
    )
