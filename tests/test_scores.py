import pathlib, sys
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))
import scores

def test_chads_vasc():
    score = scores.chads_vasc(True, True, 70, False, False, False, False)
    assert score == 3
    assert scores.chads_vasc_risk(score) == "высокий риск"


def test_has_bled_low():
    score = scores.has_bled(False, False, False, False, False, False, False, False, False)
    assert score == 0
    assert scores.has_bled_risk(score) == "низкий риск"


def test_atria_high():
    score = scores.atria_bleeding(True, True, False, False, False)
    assert score == 6
    assert scores.atria_bleeding_risk(score) == "высокий риск"


def test_arc_hbr():
    risk = scores.arc_hbr(0, 1)
    assert risk == "не высокий риск кровотечения"
    risk2 = scores.arc_hbr(1, 0)
    assert risk2 == "высокий риск кровотечения"


def test_egfr_category():
    egfr = scores.egfr_ckd_epi(1.0, 50, False)
    assert scores.egfr_category(egfr) in {"норма или высокая", "слегка снижена"}
