import argparse
from pathlib import Path
from src.train import run_validation
from src.predict import make_submission

def main():
    parser = argparse.ArgumentParser(description="F4 package delivery time prediction")
    parser.add_argument("command", choices=["validate", "predict", "submit"],
                        help="validate: out-of-time validation; predict: create submission; submit: validate if needed then create submission")
    args = parser.parse_args()

    if args.command == "validate":
        run_validation()
    elif args.command == "predict":
        make_submission()
    else:
        offsets = Path("models/provider_offsets.json")
        if not offsets.exists():
            print("No calibration file found. Running independent time validation first...")
            run_validation()
        make_submission()

if __name__ == "__main__":
    main()
