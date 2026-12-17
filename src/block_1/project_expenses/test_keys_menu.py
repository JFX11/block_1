import menu


def check_to_kopecks():
    assert menu.to_kopecks("150") == 15000
    assert menu.to_kopecks("1500.4") == 150040
    assert menu.to_kopecks("0") == 0
    assert menu.to_kopecks("1.") == 100
    assert menu.to_kopecks(".50") == 50
    assert menu.to_kopecks("1,50") == 150
    assert menu.to_kopecks(" 15.20 ") == 1520
    assert menu.to_kopecks("001.50") == 150
    assert menu.to_kopecks("1.129") == 113
    for value in ("", "abc", "12руб", "1 5.20", " "):
        try:
            menu.to_kopecks(value)
        except ValueError:
            pass
        else:
            raise AssertionError(f"Для {value!r} ожидался ValueError")


def check_add_kopecs():
    pass


if __name__ == "__main__":
    check_to_kopecks()
