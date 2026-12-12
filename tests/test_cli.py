from msgcheck_cc.cli import main


def test_valid_file_returns_zero(tmp_path, capsys):
    path = tmp_path / "COMMIT_EDITMSG"
    path.write_text("docs: explain install steps\n", encoding="utf-8")
    assert main(["check", str(path)]) == 0
    assert capsys.readouterr().out == ""


def test_invalid_file_returns_one_and_prints_problems(tmp_path, capsys):
    path = tmp_path / "COMMIT_EDITMSG"
    path.write_text("Added stuff.\n", encoding="utf-8")
    assert main(["check", str(path)]) == 1
    out = capsys.readouterr().out
    assert str(path) in out
    assert "line 1" in out


def test_utf8_bom_from_windows_editors_is_accepted(tmp_path):
    path = tmp_path / "COMMIT_EDITMSG"
    path.write_bytes("feat: añadir login\n".encode("utf-8-sig"))
    assert main(["check", str(path)]) == 0


def test_missing_file_returns_two(tmp_path, capsys):
    assert main(["check", str(tmp_path / "nope.txt")]) == 2
    assert "cannot read input" in capsys.readouterr().err


def test_stdin_is_checked_when_no_file_given(monkeypatch, capsys):
    import io

    monkeypatch.setattr("sys.stdin", io.StringIO("fix: stop crash\n"))
    assert main(["check"]) == 0
    monkeypatch.setattr("sys.stdin", io.StringIO("bad message\n"))
    assert main(["check"]) == 1
    assert "<stdin>" in capsys.readouterr().out
