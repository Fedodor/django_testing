from http import HTTPStatus

from django.contrib.auth import SESSION_KEY
from django.test import Client

from .constants_and_parent_test_class import (
    ParentTestClass, EDIT_URL, DELETE_URL, DETAIL_URL,
    URL_ADD_NOTE, URL_HOME_PAGE, URL_NOTES_LIST, URL_SUCCESS,
    URL_USER_LOGIN, URL_USER_LOGOUT, URL_USER_SIGNUP,
    REDIRECT_URL_FOR_AFTER_EDIT, REDIRECT_URL_FOR_AFTER_DELETE,
    REDIRECT_URL_FOR_DETAIL_URL
)


class TestPagesAvaibility(ParentTestClass):

    def test_pages_availability_for_all_users(self):
        cases = [
            [URL_ADD_NOTE, self.auth_client, HTTPStatus.OK],
            [URL_NOTES_LIST, self.auth_client, HTTPStatus.OK],
            [URL_SUCCESS, self.auth_client, HTTPStatus.OK],
            [EDIT_URL, self.auth_client, HTTPStatus.OK],
            [DELETE_URL, self.auth_client, HTTPStatus.OK],
            [DETAIL_URL, self.auth_client, HTTPStatus.OK],
            [EDIT_URL, self.auth_reader, HTTPStatus.NOT_FOUND],
            [DELETE_URL, self.auth_reader, HTTPStatus.NOT_FOUND],
            [DETAIL_URL, self.auth_reader, HTTPStatus.NOT_FOUND],
            [URL_HOME_PAGE, self.anonymous, HTTPStatus.OK],
            [URL_USER_LOGIN, self.anonymous, HTTPStatus.OK],
            [URL_USER_LOGOUT, self.anonymous, HTTPStatus.METHOD_NOT_ALLOWED],
            [URL_USER_SIGNUP, self.anonymous, HTTPStatus.OK]
        ]
        for url, client, expected_status in cases:
            with self.subTest(
                client=client, url=url, expected_status=expected_status
            ):
                self.assertEqual(
                    client.get(url).status_code, expected_status
                )

    def test_logout_requires_csrf_protected_post(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.author)
        client.get(URL_HOME_PAGE)
        response = client.post(URL_USER_LOGOUT)
        self.assertEqual(response.status_code, HTTPStatus.FORBIDDEN)
        self.assertIn(SESSION_KEY, client.session)
        response = client.post(
            URL_USER_LOGOUT,
            {'csrfmiddlewaretoken': client.cookies['csrftoken'].value},
        )
        self.assertEqual(response.status_code, HTTPStatus.OK)
        self.assertNotIn(SESSION_KEY, client.session)

    def test_redirect_for_anonymous_client(self):
        url_redirects = {
            DETAIL_URL: REDIRECT_URL_FOR_DETAIL_URL,
            DELETE_URL: REDIRECT_URL_FOR_AFTER_DELETE,
            EDIT_URL: REDIRECT_URL_FOR_AFTER_EDIT
        }
        for url, redirect_url in url_redirects.items():
            with self.subTest(url=url, redirect_url=redirect_url):
                self.assertRedirects(self.client.get(url), redirect_url)
