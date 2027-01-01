"""Finding the game and the tools through Steam, with an invented Steam folder."""
import pytest

import find_game
from fake_game import install, set_version


def test_finds_game_and_tools_in_a_second_library(tmp_path):
    steam = install(tmp_path)
    found = find_game.locate(steam=steam)
    assert found.game.name == "Arma Reforger"
    assert found.workbench.is_file()
    assert (found.version, found.build) == ("1.9.0.42", "111")


def test_given_folders_win(tmp_path):
    install(tmp_path)
    other = install(tmp_path / "other", version="1.8.0.13")
    common = tmp_path / "other" / "Library ü" / "steamapps" / "common"
    found = find_game.locate(steam=other, game=common / "Arma Reforger", tools=common / "Arma Reforger Tools")
    assert found.version == "1.8.0.13"


def test_without_steam_it_asks_for_the_folders(tmp_path):
    with pytest.raises(find_game.Problem, match="--game"):
        find_game.locate(steam=tmp_path / "nothing")


def test_names_the_missing_tools(tmp_path):
    steam = install(tmp_path)
    (tmp_path / "Library ü" / "steamapps" / "appmanifest_1874910.acf").unlink()
    with pytest.raises(find_game.Problem, match="Arma Reforger Tools"):
        find_game.locate(steam=steam)


def test_different_versions_stop_the_run(tmp_path):
    steam = install(tmp_path)
    set_version(tmp_path, "1.9.0.50")
    with pytest.raises(find_game.Problem, match=r"1\.9\.0\.50.*1\.9\.0\.42"):
        find_game.locate(steam=steam)
    assert find_game.locate(steam=steam, ignore_version=True).version == "1.9.0.50"


@pytest.mark.parametrize("flags, ready", [("4", True), ("6", True), ("1026", False), ("36", False)])
def test_waits_for_steam_to_finish_an_update(tmp_path, flags, ready):
    steam = install(tmp_path, flags=flags)
    if ready:
        find_game.locate(steam=steam)
    else:
        with pytest.raises(find_game.Problem, match="Steam"):
            find_game.locate(steam=steam)
