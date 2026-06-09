import math
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--type")
parser.add_argument("--principal", type=float)
parser.add_argument("--periods", type=int)
parser.add_argument("--interest", type=float)
parser.add_argument("--payment", type=float)
args = parser.parse_args()

def incorrect():
    print("Incorrect parameters")

if not args.type or args.type not in ["annuity", "diff"]:
    incorrect()
elif not args.interest:
    incorrect()
elif args.type == "diff" and args.payment:
    incorrect()
elif any(v is not None and v < 0 for v in [args.principal, args.periods, args.interest, args.payment]):
    incorrect()
elif args.type == "diff":
    total = 0
    i = args.interest / (12 * 100)
    for m in range(1, args.periods + 1):
        dm = math.ceil(args.principal / args.periods + i * (args.principal - args.principal * (m - 1) / args.periods))
        total += dm
        print(f"Month {m}: payment is {dm}")
    print(f"\nOverpayment = {total - round(args.principal)}")
elif args.type == "annuity":
    i = args.interest / (12 * 100)
    if not args.periods:
        n = math.ceil(math.log(args.payment / (args.payment - i * args.principal), 1 + i))
        years = n // 12
        months = n % 12
        if years == 0:
            print(f"It will take {months} months to repay this loan!")
        elif months == 0:
            print(f"It will take {years} years to repay this loan!")
        else:
            print(f"It will take {years} years and {months} months to repay this loan!")
        print(f"Overpayment = {round(args.payment * n - args.principal)}")
    elif not args.payment:
        a = math.ceil(args.principal * (i * (1 + i) ** args.periods) / ((1 + i) ** args.periods - 1))
        print(f"Your annuity payment = {a}!")
        print(f"Overpayment = {round(a * args.periods - args.principal)}")
    elif not args.principal:
        p = round(args.payment / ((i * (1 + i) ** args.periods) / ((1 + i) ** args.periods - 1)))
        print(f"Your loan principal = {p}!")
        print(f"Overpayment = {round(args.payment * args.periods - p)}")
    else:
        incorrect()