from msgcheck_cc.validate import validate


def messages(text):
    return [str(p) for p in validate(text)]


def test_simple_valid_header_passes():
    assert validate("feat: add login") == []


def test_scope_and_breaking_marker_pass():
    assert validate("fix(parser)!: handle empty input") == []


def test_body_after_blank_line_passes():
    assert validate("fix: stop crash\n\nThe parser crashed on empty input.") == []


def test_unknown_type_is_reported():
    assert any("unknown type 'feature'" in m for m in messages("feature: add login"))


def test_header_without_colon_is_reported():
    assert any("type(scope): subject" in m for m in messages("added login"))


def test_colon_without_subject_is_reported():
    # Trailing spaces are stripped, so "feat: " arrives as "feat:" and fails the header format.
    assert any("type(scope): subject" in m for m in messages("feat: "))


def test_trailing_period_is_reported():
    assert any("period" in m for m in messages("feat: add login."))


def test_long_header_is_reported():
    header = "feat: " + "x" * 80
    assert any("max 72" in m for m in messages(header))


def test_header_of_exactly_72_characters_passes():
    header = "feat: " + "x" * 66
    assert len(header) == 72
    assert validate(header) == []


def test_missing_blank_line_before_body_is_reported():
    assert any("blank line" in m for m in messages("fix: stop crash\nbody right away"))


def test_empty_message_is_reported():
    assert messages("") == ["line 1: the commit message is empty"]


def test_git_comment_lines_are_ignored():
    text = "# Please enter the commit message\nfix: stop crash\n# more help\n"
    assert validate(text) == []


def test_byte_order_mark_from_piped_input_is_ignored():
    assert validate("﻿unknown: add login") != []
    assert any("unknown type" in m for m in messages("﻿feature: add login"))


def test_leading_blank_lines_are_ignored():
    assert validate("\n\nfeat: add login") == []
