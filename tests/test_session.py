from src.session import Session


def test_session_creation():
    session = Session()

    assert session.user_name is None
    assert session.session_data == {}


def test_set_user_name():
    session = Session()

    session.set_user_name("madhumitha")

    assert session.user_name == "Madhumitha"


def test_get_user_name():
    session = Session()

    session.set_user_name("madhumitha")

    assert session.get_user_name() == "Madhumitha"


def test_has_user_name():
    session = Session()

    assert session.has_user_name() is False

    session.set_user_name("Madhumitha")

    assert session.has_user_name() is True


def test_remember():
    session = Session()

    session.remember("favorite_language", "Python")

    assert session.session_data["favorite_language"] == "Python"


def test_recall():
    session = Session()

    session.remember("favorite_language", "Python")

    assert session.recall("favorite_language") == "Python"


def test_recall_missing_key():
    session = Session()

    assert session.recall("unknown") is None


def test_clear_session():
    session = Session()

    session.set_user_name("Madhumitha")
    session.remember("favorite_language", "Python")

    session.clear_session()

    assert session.user_name is None
    assert session.session_data == {}
    assert session.has_user_name() is False