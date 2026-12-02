"""CLI for controlled, offline SHA-1 experiments."""
import argparse
import json
from pathlib import Path
from .engine import run_experiment, sha1_hex
from .loaders import load_hashes, load_words
from .strategies import dictionary, mixed, numeric

STRATEGIES = ("dictionary", "numeric", "mixed", "two-word", "three-word")

def candidates_for(name, words, args):
    if name == "dictionary":
        return dictionary.generate_candidates(words)
    if name == "numeric":
        return numeric.generate_candidates(max_digits=args.max_digits)
    if name == "mixed":
        return mixed.generate_candidates(words, max_suffix_digits=args.max_suffix_digits)
    if name == "two-word":
        return dictionary.generate_two_word_candidates(words)
    if name == "three-word":
        return dictionary.generate_three_word_candidates(words)
    raise ValueError(f"Unknown strategy: {name}")

def main() -> None:
    parser = argparse.ArgumentParser(description="Authorized offline SHA-1 recovery experiments")
    parser.add_argument("--hashes", required=True, help="Two columns: user ID and SHA-1 digest")
    parser.add_argument("--dictionary", required=True, help="One lowercase dictionary word per line")
    parser.add_argument("--strategy", choices=(*STRATEGIES, "all"), default="all")
    parser.add_argument("--max-candidates", type=int, default=100_000, help="Candidate limit per strategy")
    parser.add_argument("--max-digits", type=int, default=4, help="Numeric-only maximum length (3–10)")
    parser.add_argument("--max-suffix-digits", type=int, default=2, help="Mixed suffix length (1–5)")
    parser.add_argument("--verify-control", action="store_true", help="Check user 1 against 123456")
    parser.add_argument("--output", help="Write JSON summary (safe unless --show-matches)")
    parser.add_argument("--show-matches", action="store_true", help="Include recovered plaintext locally; do not publish")
    args = parser.parse_args()
    if args.max_candidates <= 0:
        parser.error("--max-candidates must be positive")
    hashes = load_hashes(args.hashes)
    words = load_words(args.dictionary)
    if args.verify_control and hashes.get("1") != sha1_hex("123456"):
        parser.error("Control check failed: User 1 != SHA1(123456)")
    completed: dict[str, str] = {}
    experiments = []
    sequence = STRATEGIES if args.strategy == "all" else (args.strategy,)
    for name in sequence:
        remaining = {uid: digest for uid, digest in hashes.items() if uid not in completed}
        if not remaining:
            break
        result = run_experiment(remaining, candidates_for(name, words, args), strategy=name,
                                max_candidates=args.max_candidates)
        completed.update(result.matches)
        experiments.append({
            "strategy": name, "candidates_tested": result.attempts,
            "seconds": round(result.seconds, 5),
            "candidates_per_second": round(result.candidates_per_second, 2),
            "newly_recovered": len(result.matches), "search_exhausted": result.exhausted,
        })
    output = {
        "hash_count": len(hashes), "dictionary_size": len(words),
        "control_verified": args.verify_control,
        "recovered_count": len(completed), "recovered_user_ids": sorted(completed),
        "experiments": experiments,
        "max_candidates_per_strategy": args.max_candidates,
    }
    if args.show_matches:
        output["SENSITIVE_recovered_plaintexts"] = completed
    rendered = json.dumps(output, indent=2)
    print(rendered)
    if args.output:
        Path(args.output).parent.mkdir(parents=True, exist_ok=True)
        Path(args.output).write_text(rendered + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
