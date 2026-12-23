# this_file: tests/test_conflict_owner.py
"""A file that another installed pack owns: name that pack, take nothing over."""

import pytest

from fontlab_instamix import bootstrap, extension, ledger


def _pack(root, name, ext_id, *scripts):
    for script in scripts:
        path = root / "Scripts" / script
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"# {name}\n")
    (root / "install.vfpy").write_text("")
    (root / "pyproject.toml").write_text(
        f'[project]\nname = "{name}"\nversion = "1.0"\n'
        f'[tool.fontlab-install]\nid = "{ext_id}"\nname = "{name}"\npackages = []\n'
    )
    return root


def _install(root, data, copy):
    return bootstrap.install_project(
        root, data, copy=copy, requirements=lambda *args: None
    )


@pytest.fixture
def packs(tmp_path):
    old = _pack(
        tmp_path / "old",
        "fontlab-python-scriptmix",
        "com.fontlab.python-scriptmix",
        "Reports/Event Log.py",
        "Reports/Kept.py",
    )
    new = _pack(
        tmp_path / "new",
        "fontlab-python-lessons",
        "com.fontlab.python-examples",
        "Reports/Event Log.py",
    )
    return old, new


@pytest.mark.parametrize("copy", [False, True])
def test_install_when_other_pack_owns_file_then_message_names_it_and_order_works(
    data, packs, copy
):
    old, new = packs
    _install(old, data, copy)
    script = data / "Scripts/Reports/Event Log.py"
    with pytest.raises(extension.InstallError) as caught:
        _install(new, data, copy)
    text = str(caught.value)
    assert (
        "These files belong to FontLab Python Scriptmix. "
        "Update Scriptmix first, then run this installer again." in text
    )
    assert (
        "If Scriptmix is already up to date, move these files to a backup folder "
        "outside Scripts, then run this installer again." in text
    )
    assert str(script) in text
    assert "Kept.py" not in text
    assert "separate backup" not in text, "nothing to move by hand"
    assert script.read_text() == "# fontlab-python-scriptmix\n"
    assert ledger.read(data, "com.fontlab.python-examples") is None

    (old / "Scripts/Reports/Event Log.py").unlink()
    _install(old, data, copy)
    _install(new, data, copy)
    assert script.read_text() == "# fontlab-python-lessons\n"
    assert (data / "Scripts/Reports/Kept.py").exists()


def test_install_when_owned_file_was_changed_then_backup_advice(data, packs):
    old, new = packs
    _install(old, data, True)
    script = data / "Scripts/Reports/Event Log.py"
    script.write_text("my edit")
    with pytest.raises(extension.InstallError) as caught:
        _install(new, data, True)
    assert "belong to" not in str(caught.value), "an update would keep this file"
    assert "separate backup" in str(caught.value)
    assert script.read_text() == "my edit"


def test_install_when_owned_and_foreign_conflicts_then_both_are_explained(data, packs):
    old, new = packs
    _install(old, data, False)
    _pack(new, "fontlab-python-lessons", "com.fontlab.python-examples", "Forms/Mine.py")
    mine = data / "Scripts/Forms/Mine.py"
    mine.parent.mkdir()
    mine.write_text("mine")
    with pytest.raises(extension.InstallError) as caught:
        _install(new, data, False)
    owned, foreign = str(caught.value).split(
        "outside Scripts, then run this installer again."
    )
    assert "Scriptmix" in owned
    assert str(mine) in foreign and "separate backup" in foreign
    assert mine.read_text() == "mine"
