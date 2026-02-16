import pytest

@pytest.mark.Sanity
def test_login():
    print("Logn success...!!")


def test_logoff():
    print("Logout successfully...!!")


@pytest.mark.Sanity
def test_cal():
    print(5 + 4)
