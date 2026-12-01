from unittest.mock import Mock

import pytest

from funlesson import fetch


def test_short_link_resolves_relative_redirect(monkeypatch):
    connection = Mock()
    connection.getresponse.side_effect = [
        Mock(status=302, getheader=Mock(return_value="/next")),
        Mock(status=200),
    ]
    monkeypatch.setattr(
        fetch.http.client, "HTTPSConnection", Mock(return_value=connection)
    )
    assert fetch._resolve_redirects("https://b23.tv/first") == "https://b23.tv/next"
    assert connection.close.call_count == 2


def test_course_download_rejects_unlisted_source():
    with pytest.raises(ValueError, match="Unsupported course URL"):
        fetch.download("https://example.org/course", ".")
