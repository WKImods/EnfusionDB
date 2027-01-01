from conftest import REPO, TOOLS

HERE = str(TOOLS / "db_paths.py")


def find_root(*args):
    import db_paths
    return db_paths.find_root(*args)


def test_env_wins(tmp_path):
    assert find_root({"ENFUSION_DB_ROOT": str(tmp_path)}, None, HERE) == str(tmp_path)


def test_quotes_and_spaces_around_env_are_ignored(tmp_path):
    assert find_root({"ENFUSION_DB_ROOT": f' "{tmp_path}" '}, None, HERE) == str(tmp_path)


def test_empty_env_falls_back_to_the_repo_folder():
    assert find_root({"ENFUSION_DB_ROOT": ""}, None, HERE) == str(REPO)


def test_exe_uses_the_folder_above_its_app_folder(tmp_path):
    exe = tmp_path / "05_APP" / "EnfusionDB.exe"
    assert find_root({}, str(exe), HERE) == str(tmp_path)
