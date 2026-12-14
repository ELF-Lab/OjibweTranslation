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


def test_tidy_repeated_notes():
    from ojibwe_translation.oj_translation_core import tidy_animate_notes as tidy
    assert tidy("I dye him/her or it (animate, proximate) (animate)") == "I dye him/her or it (animate, proximate)"
    assert tidy("I warm him/her or it (animate) (animate; mineral)") == "I warm him/her or it (animate) (mineral)"
    assert tidy("he/she or it (animate) (animate) is carved") == "he/she or it (animate) is carved"
    assert tidy("I hold him/her or it (animate) or it (animate) out") == "I hold him/her or it (animate) out"


def test_tidy_first_and_second_person():
    from ojibwe_translation.oj_translation_core import tidy_animate_notes as tidy
    assert tidy("he/she or it (animate, proximate) dyes me (animate)") == "he/she or it (animate, proximate) dyes me"
    assert tidy("he/she or it (animate, proximate) holds me or it (animate) out") == \
        "he/she or it (animate, proximate) holds me out"
    assert tidy("I dye you (all) (animate)") == "I dye you (all)"
    assert tidy("they dye us (inclusive) or it (animate)") == "they dye us (inclusive)"


def test_tidy_plural_keeps_animate():
    from ojibwe_translation.oj_translation_core import tidy_animate_notes as tidy
    assert tidy("I dye them (proximate) (animate)") == "I dye them (animate, proximate)"
    assert tidy("I dye them (animate)") == "I dye them (animate)"
    assert tidy("I hold them (proximate) or it (animate) out") == "I hold them (proximate) out"


def test_tidy_leaves_other_text_alone():
    from ojibwe_translation.oj_translation_core import tidy_animate_notes as tidy
    for s in ("it (inanimate) is pinned down", "he/she or it (animate, proximate) has a sweaty hand",
              "I attach it (animate) using something", "they (inanimate) are five"):
        assert tidy(s) == s
