from csv_data_checker.checker import find_missing_fields


def test_find_missing_fields_good_row() -> None:
    row = {"order_id": "1", "customer": "Ana", "email": "ana@shop.com", "qty": "2", "price": "9.99"}
    assert find_missing_fields(row) == []


def test_find_missing_fields_email_missing() -> None:
    row = {"order_id": "5", "customer": "Mark", "email": "", "qty": "3", "price": "10.50"}
    assert find_missing_fields(row) == ["email"]


def test_find_missing_fields_spaces_only_customer() -> None:
    row = {"order_id": "8", "customer": " ", "email": "cara@shop.com", "qty": "7", "price": "3.65"}
    assert find_missing_fields(row) == ["customer"]


def test_find_missing_fields_two_missing_fields() -> None:
    row = {"order_id": "8", "customer": " ", "email": "cara@shop.com", "qty": "7", "price": ""}
    assert find_missing_fields(row) == ["customer", "price"]
