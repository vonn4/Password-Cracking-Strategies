"""Command-line interface for bounded offline experiments."""
import argparse
import json

from .engine import run_experiment, sha1_hex
from .loaders import load_hashes, load_words
from .strategies import dictionary, numeric


def main() -> None:
    parser = argparse.ArgumentParser(description="Authorized offline SHA-1 strategy experiment")
    parser.add_argument("--hashes", required=True)
    parser.add_argument("--dictionary", required=True)
    parser.add_argument("--strategy", choices=["dictionary", "numeric"], default="dictionary")
    parser.add_argument("--max-candidates", type=int, default=100_000)
    parser.add_argument("--max-digits", type=int, default=4)
    parser.add_argument("--verify-control", action="store_true")
    parser.add_argument("--show-matches", action="store_true", help="Sensitive local output; do not publish")
    args = parser.parse_args()
    targets = load_hashes(args.hashes)
    words = load_words(args.dictionary)
    if args.verify_control and targets.get("1") != sha1_hex("123456"):
        parser.error("Control check failed: user 1 does not match 123456")
    candidates = (dictionary.generate_candidates(words) if args.strategy == "dictionary"
                  else numeric.generate_candidates(max_digits=args.max_digits))
    result = run_experiment(targets, candidates, strategy=args.strategy, max_candidates=args.max_candidates)
    output = {
        "strategy": result.strategy,
        "target_count": len(targets),
        "candidates_tested": result.attempts,
        "seconds": round(result.seconds, 6),
        "candidates_per_second": round(result.candidates_per_second, 2),
        "matches_found": len(result.matches),
        "matched_user_ids": sorted(result.matches),
        "search_exhausted": result.exhausted,
    }
    if args.show_matches:
        output["matches_SENSITIVE_DO_NOT_SHARE"] = result.matches
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
