import pytest

from faker import Faker

from tests.test_types.user import RandomUser

fake = Faker()

@pytest.fixture
def a_random_user() -> RandomUser:
    first_name = fake.first_name()
    last_name = fake.last_name()
    suffix = fake.text(max_nb_chars=8, ext_word_list=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p'])
    name = first_name + ' ' + last_name
    password = 'Password12!'
    email = 'success+' + first_name + '-' + last_name + '-' + suffix + '@simulator.amazonses.com'

    return {
        name,
        password,
        email
    }
