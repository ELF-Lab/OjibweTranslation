"""Third-person singular animate pronouns say that the referent may be a thing, and that it is animate.

The OPD writes "s/he or it (animate)"; the translations follow it, keeping the
proximate/obviative label in the same bracket.
"""
import ojibwe_translation.oj_en_translation as oj_to_en
from ojibwe_translation.oj_translation_core import replace_possessive_reflexive_words


def test_subjects():
    assert oj_to_en.convert_fst_subject_tag_to_en_pronoun("3SgSubj") == "he/she or it (animate)"
    assert oj_to_en.convert_fst_subject_tag_to_en_pronoun("3SgProxSubj") == "he/she or it (animate, proximate)"
    assert oj_to_en.convert_fst_subject_tag_to_en_pronoun("3SgObvSubj") == "he/she or it (animate, obviative)"
    # plural and inanimate subjects are unchanged
    assert oj_to_en.convert_fst_subject_tag_to_en_pronoun("3PlProxSubj") == "they (proximate)"
    assert oj_to_en.convert_fst_subject_tag_to_en_pronoun("0SgSubj") == "it (inanimate)"


def test_objects():
    assert oj_to_en.convert_fst_object_tag_to_en_pronoun("3SgObj") == "him/her or it (animate)"
    assert oj_to_en.convert_fst_object_tag_to_en_pronoun("3SgProxObj") == "him/her or it (animate, proximate)"
    assert oj_to_en.convert_fst_object_tag_to_en_pronoun("3SgObvObj") == "him/her or it (animate, obviative)"
    assert oj_to_en.convert_fst_object_tag_to_en_pronoun("3PlProxObj") == "them (proximate)"
    assert oj_to_en.convert_fst_object_tag_to_en_pronoun("0SgObj") == "it"


def test_possessive_and_reflexive():
    assert replace_possessive_reflexive_words("he lifts one's arm", "3sgproxsubj") == \
        "he lifts his/her or its (animate, proximate) arm"
    assert replace_possessive_reflexive_words("he looks at oneself", "3sgproxsubj") == \
        "he looks at him/herself or itself (animate, proximate)"
    assert replace_possessive_reflexive_words("I look at oneself", "1sgsubj") == "I look at myself"
