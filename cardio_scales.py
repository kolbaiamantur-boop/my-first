import argparse


def calc_chads2(args: argparse.Namespace) -> int:
    """Calculate CHADS2 score."""
    score = 0
    score += 1 if args.chf else 0
    score += 1 if args.hypertension else 0
    score += 1 if args.age >= 75 else 0
    score += 1 if args.diabetes else 0
    score += 2 if args.stroke else 0
    return score


def calc_cha2ds2_vasc(args: argparse.Namespace) -> int:
    """Calculate CHA2DS2-VASc score."""
    score = 0
    score += 1 if args.chf else 0
    score += 1 if args.hypertension else 0
    if args.age >= 75:
        score += 2
    elif 65 <= args.age <= 74:
        score += 1
    score += 1 if args.diabetes else 0
    score += 2 if args.stroke else 0
    score += 1 if args.vascular else 0
    score += 1 if args.female else 0
    return score


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Cardiology risk score calculator"
    )
    subparsers = parser.add_subparsers(dest="scale", required=True)

    # CHADS2
    chads2 = subparsers.add_parser("chads2", help="Calculate CHADS2 score")
    chads2.add_argument("--chf", action="store_true", help="Congestive heart failure")
    chads2.add_argument("--hypertension", action="store_true", help="Hypertension")
    chads2.add_argument("--age", type=int, required=True, help="Age in years")
    chads2.add_argument("--diabetes", action="store_true", help="Diabetes mellitus")
    chads2.add_argument(
        "--stroke", action="store_true", help="Prior stroke or transient ischemic attack"
    )
    chads2.set_defaults(func=calc_chads2)

    # CHA2DS2-VASc
    cha = subparsers.add_parser(
        "cha2ds2-vasc", help="Calculate CHA2DS2-VASc score"
    )
    cha.add_argument("--chf", action="store_true", help="Congestive heart failure")
    cha.add_argument("--hypertension", action="store_true", help="Hypertension")
    cha.add_argument("--age", type=int, required=True, help="Age in years")
    cha.add_argument("--diabetes", action="store_true", help="Diabetes mellitus")
    cha.add_argument(
        "--stroke",
        action="store_true",
        help="Prior stroke, transient ischemic attack, or thromboembolism",
    )
    cha.add_argument(
        "--vascular",
        action="store_true",
        help="Vascular disease (e.g., MI, PAD, or aortic plaque)",
    )
    cha.add_argument("--female", action="store_true", help="Female sex")
    cha.set_defaults(func=calc_cha2ds2_vasc)

    args = parser.parse_args()
    score = args.func(args)
    print(f"{args.scale.upper()} score: {score}")


if __name__ == "__main__":
    main()
