import pytest

from playlist import Playlist


def make_playlist():
    playlist = Playlist()
    for code in ["ZM001", "ZM002", "ZM003", "ZM004"]:
        playlist.add_last(code)
    return playlist


def test_count_all_nodes_and_preserve_playlist():
    playlist = make_playlist()

    assert playlist.count() == 4
    assert playlist.to_text() == "ZM001 -> ZM002 -> ZM003 -> ZM004 -> None"


def test_find_existing_code_and_preserve_head():
    playlist = make_playlist()
    original_head = playlist.head

    assert playlist.find("ZM003") == 2
    assert playlist.head is original_head
    assert playlist.to_text() == "ZM001 -> ZM002 -> ZM003 -> ZM004 -> None"


def test_find_missing_code_returns_none_and_preserves_playlist():
    playlist = make_playlist()
    original_head = playlist.head

    assert playlist.find("ZM999") is None
    assert playlist.head is original_head
    assert playlist.to_text() == "ZM001 -> ZM002 -> ZM003 -> ZM004 -> None"


def test_count_empty_playlist():
    empty = Playlist()

    assert empty.count() == 0
    assert empty.find("ZM001") is None
    assert empty.to_text() == "None"
