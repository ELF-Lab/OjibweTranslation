"""Templates are read as data (ast.literal_eval), never run as code."""
import logging

import pandas as pd

from ojibwe_translation.oj_translation_core import verb_oj2en


def frame(templates):
    return pd.DataFrame([{"lemma": "waabam", "definition": "see h/", "type": "vta", "llm_templates": templates}])


def test_valid_templates_parse():
    result = verb_oj2en("waabam", frame("{'verbs': ['see'], 'templates': ['{{subject}} see {{object}}']}"))
    assert result == {"verbs": ["see"], "templates": ["{{subject}} see {{object}}"]}


def test_code_in_the_csv_is_not_run(tmp_path, caplog):
    marker = tmp_path / "ran"
    payload = f"__import__('pathlib').Path({str(marker)!r}).touch()"
    with caplog.at_level(logging.WARNING):
        result = verb_oj2en("waabam", frame(payload))
    assert result is None
    assert not marker.exists()
    assert any("waabam" in r.getMessage() for r in caplog.records if r.levelno == logging.WARNING)
