"""Eight focused tests: four lexer cases and four parser cases.

Run from the folder containing sounderLive.py:
    python -m pytest tests/tests.py -v

"""

import pytest

import sounderLive as app


# Four lexer cases.

def test_lex_valid_declaration():
    assert app.lex_config('Kick : Z -> "kick.wav"') == [
        ("IDENT", "Kick"),
        ("COLON", ":"),
        ("IDENT", "Z"),
        ("ARROW", "->"),
        ("STRING", '"kick.wav"'),
    ]


def test_lex_ignores_comments():
    text = '# drum kit\nKick : Z -> "kick.wav" # kick drum\n'
    assert app.lex_config(text) == app.lex_config('Kick : Z -> "kick.wav"')


def test_lex_ignores_whitespace():
    text = '\t Kick\r\n :  Z\t ->\n "kick.wav" \n'
    assert app.lex_config(text) == app.lex_config('Kick : Z -> "kick.wav"')


def test_lex_rejects_unexpected_character():
    with pytest.raises(SyntaxError, match="Unexpected character"):
        app.lex_config('Kick : Z -> "kick.wav" @')


# Four configuration-parser cases.

def test_build_valid_mapping():
    keymap = app.build_sampler(app.lex_config('Kick : Z -> "kick.wav"'))
    assert set(keymap) == {"z"}
    assert keymap["z"]["name"] == "Kick"
    assert keymap["z"]["filename"] == "kick.wav"
    assert keymap["z"]["choke"] is None


def test_build_optional_choke_group():
    tokens = app.lex_config('OpenHat : V -> "open.wav" choke=hihat')
    keymap = app.build_sampler(tokens)
    assert keymap["v"]["choke"] == "hihat"


def test_build_rejects_duplicate_key():
    tokens = app.lex_config(
        'Kick : Z -> "kick.wav"\nSnare : z -> "snare.wav"'
    )
    with pytest.raises(ValueError, match="Key is already assigned"):
        app.build_sampler(tokens)


def test_build_rejects_incomplete_declaration():
    tokens = app.lex_config('Kick : Z ->')
    with pytest.raises(SyntaxError, match="Incomplete instrument configuration"):
        app.build_sampler(tokens)
