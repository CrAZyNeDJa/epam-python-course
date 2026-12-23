from typing import Dict, Any, Callable, Iterable

DataType = Iterable[Dict[str, Any]]
ModifierFunc = Callable[[DataType], DataType]


def query(data: DataType, selector: ModifierFunc,
          *filters: ModifierFunc) -> DataType:
    result = data
    for f in filters:
        result = f(result)
    return selector(result)
    


def select(*columns: str) -> ModifierFunc:
    def select_col(data):
        lst = []
        for item in data:
            row = {}
            for col in columns:
                row[col] =  item[col]
            lst.append(row)
        return lst
    return select_col


def field_filter(column: str, *values: Any) -> ModifierFunc:
    def do_filter(data):
        return list(filter(lambda item: item[column] in values, data))
    return do_filter


def test_query():
    friends = [
        {'name': 'Sam', 'gender': 'male', 'sport': 'Basketball'}
    ]
    value = query(
        friends,
        select(*('name', 'gender', 'sport')),
        field_filter(*('sport', *('Basketball', 'volleyball'))),
        field_filter(*('gender', *('male',))),
    )
    assert [{'gender': 'male', 'name': 'Sam', 'sport': 'Basketball'}] == value


if __name__ == "__main__":
    test_query()

