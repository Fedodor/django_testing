from http import HTTPStatus

import pytest
from django.contrib.auth import SESSION_KEY
from django.test import Client
from pytest_django.asserts import assertRedirects
from pytest_lazy_fixtures import lf

pytestmark = pytest.mark.django_db

CLIENT = lf('client')
AUTHOR = lf('author_client')
ADMIN = lf('admin_client')

URL_HOME_PAGE = lf('url_home_page')
URL_USER_LOGIN = lf('url_user_login')
URL_USER_LOGOUT = lf('url_user_logout')
URL_USER_SIGNUP = lf('url_user_signup')
URL_EDIT_COMMENT = lf('url_edit_comment')
URL_DELETE_COMMENT = lf('url_delete_comment')

EXPECTED_EDIT_URL = lf('expected_edit_url')
EXPECTED_DELETE_URL = lf('expected_delete_url')


@pytest.mark.parametrize(
    'url, parametrized_client, expected_status',
    (
        (URL_HOME_PAGE, CLIENT, HTTPStatus.OK),
        (URL_USER_LOGIN, CLIENT, HTTPStatus.OK),
        (URL_USER_LOGOUT, CLIENT, HTTPStatus.METHOD_NOT_ALLOWED),
        (URL_USER_SIGNUP, CLIENT, HTTPStatus.OK),
        (URL_EDIT_COMMENT, AUTHOR, HTTPStatus.OK),
        (URL_DELETE_COMMENT, AUTHOR, HTTPStatus.OK),
        (URL_EDIT_COMMENT, ADMIN, HTTPStatus.NOT_FOUND),
        (URL_DELETE_COMMENT, ADMIN, HTTPStatus.NOT_FOUND),
    )
)
def test_pages_availability_for_all_users(
        url, parametrized_client, expected_status
):
    assert parametrized_client.get(url).status_code == expected_status


@pytest.mark.parametrize(
    'url, expected_url',
    (
        (URL_EDIT_COMMENT, EXPECTED_EDIT_URL),
        (URL_DELETE_COMMENT, EXPECTED_DELETE_URL),
    )
)
def test_redirect_for_anonymous_client(
    client, url, expected_url
):
    assertRedirects(client.get(url), expected_url)


def test_logout_requires_csrf_protected_post(author, url_home_page,
                                             url_user_logout):
    client = Client(enforce_csrf_checks=True)
    client.force_login(author)
    client.get(url_home_page)
    assert client.post(url_user_logout).status_code == HTTPStatus.FORBIDDEN
    assert SESSION_KEY in client.session
    response = client.post(
        url_user_logout,
        {'csrfmiddlewaretoken': client.cookies['csrftoken'].value},
    )
    assert response.status_code == HTTPStatus.OK
    assert SESSION_KEY not in client.session
