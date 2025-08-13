"""Utility functions to compute various medical risk scores.
These implementations are simplified and are not a substitute for
professional medical tools. Use for educational purposes only."""
from dataclasses import dataclass
from typing import Optional
import math

# GRACE score (simplified logistic regression)

def grace_score(age: int, heart_rate: int, systolic_bp: int, creatinine: float,
                killip_class: int, cardiac_arrest: bool, st_deviation: bool,
                elevated_enzymes: bool) -> float:
    """Calculate a simplified GRACE risk score for in-hospital mortality.
    Parameters follow the standard GRACE model. Coefficients are approximated
    from published sources. Returns estimated probability of death as percent.
    """
    # coefficients (approximate)
    intercept = -7.7035
    coeff_age = 0.0556
    coeff_hr = 0.0094
    coeff_sbp = -0.0048
    coeff_creat = 0.1545
    coeff_killip = {1: 0.0, 2: 0.684, 3: 1.342, 4: 1.820}
    coeff_arrest = 0.872
    coeff_st = 0.541
    coeff_enz = 0.758

    log_odds = (
        intercept
        + coeff_age * age
        + coeff_hr * heart_rate
        + coeff_sbp * systolic_bp
        + coeff_creat * creatinine
        + coeff_killip.get(killip_class, 0)
        + (coeff_arrest if cardiac_arrest else 0)
        + (coeff_st if st_deviation else 0)
        + (coeff_enz if elevated_enzymes else 0)
    )
    prob = 100 / (1 + math.exp(-log_odds))
    return prob


def grace_risk_category(probability: float) -> str:
    """Interpret GRACE probability into risk category."""
    if probability < 3:
        return "низкий риск"
    if probability < 8:
        return "средний риск"
    return "высокий риск"


# eGFR using CKD-EPI formula

def egfr_ckd_epi(creatinine: float, age: int, female: bool, black: bool=False) -> float:
    """Estimate glomerular filtration rate (eGFR) using CKD-EPI formula.
    Creatinine in mg/dL."""
    k = 0.7 if female else 0.9
    alpha = -0.329 if female else -0.411
    min_ratio = min(creatinine / k, 1) ** alpha
    max_ratio = max(creatinine / k, 1) ** -1.209
    sex_factor = 1.018 if female else 1
    race_factor = 1.159 if black else 1
    egfr = 141 * min_ratio * max_ratio * (0.993 ** age) * sex_factor * race_factor
    return egfr


def egfr_category(egfr: float) -> str:
    if egfr >= 90:
        return "норма или высокая"
    if egfr >= 60:
        return "слегка снижена"
    if egfr >= 30:
        return "умеренно снижена"
    if egfr >= 15:
        return "значительно снижена"
    return "почечная недостаточность"


# CHADS-VASc score

def chads_vasc(congestive_hf: bool, hypertension: bool, age: int,
               diabetes: bool, stroke: bool, vascular: bool,
               female: bool) -> int:
    score = 0
    if congestive_hf:
        score += 1
    if hypertension:
        score += 1
    if age >= 75:
        score += 2
    elif age >= 65:
        score += 1
    if diabetes:
        score += 1
    if stroke:
        score += 2
    if vascular:
        score += 1
    if female:
        score += 1
    return score


def chads_vasc_risk(score: int) -> str:
    if score == 0:
        return "низкий риск"
    if score == 1:
        return "умеренный риск"
    return "высокий риск"


# HAS-BLED score

def has_bled(hypertension: bool, renal: bool, liver: bool, stroke: bool,
             bleeding: bool, labile_inr: bool, age_gt_65: bool,
             drugs: bool, alcohol: bool) -> int:
    score = sum([
        hypertension,
        renal,
        liver,
        stroke,
        bleeding,
        labile_inr,
        age_gt_65,
        drugs,
        alcohol,
    ])
    return score


def has_bled_risk(score: int) -> str:
    if score <= 1:
        return "низкий риск"
    if score == 2:
        return "умеренный риск"
    return "высокий риск"


# ATRIA bleeding risk score (ARB)

def atria_bleeding(anemia: bool, severe_renal: bool, age_gt_75: bool,
                   prior_hemorrhage: bool, hypertension: bool) -> int:
    score = 0
    if anemia:
        score += 3
    if severe_renal:
        score += 3
    if age_gt_75:
        score += 2
    if prior_hemorrhage:
        score += 1
    if hypertension:
        score += 1
    return score


def atria_bleeding_risk(score: int) -> str:
    if score <= 3:
        return "низкий риск"
    if score == 4:
        return "умеренный риск"
    return "высокий риск"


# ARC-HBR classification (HBR)

def arc_hbr(major_criteria: int, minor_criteria: int) -> str:
    """Return bleeding risk classification according to ARC-HBR."""
    if major_criteria >= 1 or minor_criteria >= 2:
        return "высокий риск кровотечения"
    return "не высокий риск кровотечения"


# Simple CLI

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Medical risk score calculator")
    sub = parser.add_subparsers(dest="cmd")

    g = sub.add_parser("grace")
    g.add_argument("age", type=int)
    g.add_argument("heart_rate", type=int)
    g.add_argument("systolic_bp", type=int)
    g.add_argument("creatinine", type=float)
    g.add_argument("killip", type=int)
    g.add_argument("cardiac_arrest", type=int, help="1 если был, 0 иначе")
    g.add_argument("st_deviation", type=int, help="1 если есть, 0 иначе")
    g.add_argument("enzymes", type=int, help="1 если повышены, 0 иначе")

    e = sub.add_parser("egfr")
    e.add_argument("creatinine", type=float)
    e.add_argument("age", type=int)
    e.add_argument("female", type=int)
    e.add_argument("black", type=int, nargs="?", default=0)

    c = sub.add_parser("chads")
    c.add_argument("congestive_hf", type=int)
    c.add_argument("hypertension", type=int)
    c.add_argument("age", type=int)
    c.add_argument("diabetes", type=int)
    c.add_argument("stroke", type=int)
    c.add_argument("vascular", type=int)
    c.add_argument("female", type=int)

    h = sub.add_parser("hasbled")
    h.add_argument("hypertension", type=int)
    h.add_argument("renal", type=int)
    h.add_argument("liver", type=int)
    h.add_argument("stroke", type=int)
    h.add_argument("bleeding", type=int)
    h.add_argument("labile_inr", type=int)
    h.add_argument("age_gt_65", type=int)
    h.add_argument("drugs", type=int)
    h.add_argument("alcohol", type=int)

    a = sub.add_parser("atria")
    a.add_argument("anemia", type=int)
    a.add_argument("severe_renal", type=int)
    a.add_argument("age_gt_75", type=int)
    a.add_argument("prior_hemorrhage", type=int)
    a.add_argument("hypertension", type=int)

    b = sub.add_parser("archbr")
    b.add_argument("major", type=int)
    b.add_argument("minor", type=int)

    args = parser.parse_args()
    if args.cmd == "grace":
        prob = grace_score(args.age, args.heart_rate, args.systolic_bp,
                            args.creatinine, args.killip,
                            bool(args.cardiac_arrest), bool(args.st_deviation),
                            bool(args.enzymes))
        print(f"Вероятность летального исхода: {prob:.1f}% ({grace_risk_category(prob)})")
    elif args.cmd == "egfr":
        val = egfr_ckd_epi(args.creatinine, args.age, bool(args.female), bool(args.black))
        print(f"eGFR: {val:.1f} мл/мин/1.73м2 ({egfr_category(val)})")
    elif args.cmd == "chads":
        score = chads_vasc(bool(args.congestive_hf), bool(args.hypertension), args.age,
                           bool(args.diabetes), bool(args.stroke), bool(args.vascular), bool(args.female))
        print(f"CHADS-VASc: {score} ({chads_vasc_risk(score)})")
    elif args.cmd == "hasbled":
        score = has_bled(bool(args.hypertension), bool(args.renal), bool(args.liver),
                          bool(args.stroke), bool(args.bleeding), bool(args.labile_inr),
                          bool(args.age_gt_65), bool(args.drugs), bool(args.alcohol))
        print(f"HAS-BLED: {score} ({has_bled_risk(score)})")
    elif args.cmd == "atria":
        score = atria_bleeding(bool(args.anemia), bool(args.severe_renal), bool(args.age_gt_75),
                               bool(args.prior_hemorrhage), bool(args.hypertension))
        print(f"ATRIA: {score} ({atria_bleeding_risk(score)})")
    elif args.cmd == "archbr":
        risk = arc_hbr(args.major, args.minor)
        print(f"ARC-HBR: {risk}")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
