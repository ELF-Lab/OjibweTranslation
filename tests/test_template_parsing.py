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


def test_opd_abbreviations_are_spelled_out():
    from ojibwe_translation.oj_translation_core import expand_opd_abbreviations as expand
    assert expand("{{subject}} be split (i.s.)") == "{{subject}} be split (mineral)"
    assert expand("{{subject}} be dense (o.s.)") == "{{subject}} be dense (organic solid)"
    assert expand("{{subject}} warm {{object}} (animate; i.s.)") == "{{subject}} warm {{object}} (animate; mineral)"
    # only inside brackets; other text is left alone
    assert expand("{{subject}} wear it (e.g., a shawl)") == "{{subject}} wear it (e.g., a shawl)"
    assert expand("this is.s. text") == "this is.s. text"


def test_abbreviations_expanded_when_templates_are_read():
    result = verb_oj2en("waabam", frame("{'verbs': ['be'], 'templates': ['{{subject}} be split (i.s.)']}"))
    assert result["templates"] == ["{{subject}} be split (mineral)"]
