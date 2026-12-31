import logging
import shutil

import pytest

import ojibwe_translation.oj_en_translation as oj_to_en
from ojibwe_translation.oj_constants import *


@pytest.fixture
def data_with_broken_vta(tmp_path):
    """A copy of the test data folder whose VTA template file is not valid CSV."""
    shutil.copytree("./data/templates", tmp_path / "templates")
    with open(tmp_path / "templates" / "vta_dict.csv", "a", encoding="utf-8") as f:
        f.write('\nbroken,"row,with,too,many,fields",vta,x,y,z\n')
    return str(tmp_path) + "/"


def test_all_templates_load():
    env = oj_to_en.initialize_environment("./data/")
    env = oj_to_en.load_templates(environment=env)
    for key in TEMPLATES_FILENAMES:
        assert env[key] is not None and len(env[key]) > 0


def test_one_broken_file_does_not_stop_the_others(data_with_broken_vta, caplog):
    env = oj_to_en.initialize_environment(data_with_broken_vta)
    with caplog.at_level(logging.WARNING):
        env = oj_to_en.load_templates(environment=env)
    # the files after the broken one still load
    for key in (ENV_VTI_DICTIONARY_DF, ENV_VAI_DICTIONARY_DF, ENV_VII_DICTIONARY_DF):
        assert env[key] is not None and len(env[key]) > 0
    # the broken one is named in a warning
    assert any("vta_dict.csv" in r.getMessage() for r in caplog.records if r.levelno == logging.WARNING)


def test_strict_raises(data_with_broken_vta):
    env = oj_to_en.initialize_environment(data_with_broken_vta)
    with pytest.raises(ValueError, match="vta_dict.csv"):
        oj_to_en.load_templates(environment=env, strict=True)


def test_missing_file_is_named(tmp_path):
    env = oj_to_en.initialize_environment(str(tmp_path) + "/")
    with pytest.raises(ValueError, match="ob_en_dict.csv"):
        oj_to_en.load_templates(environment=env, strict=True)
