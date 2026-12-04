"""
The one thing to run after you've played: pulls new games, runs the engine
over them, refreshes the mistake/clock-pattern reports, and rebuilds the
drill board. Also used by setup_wizard.py for the very first run.

Usage:
    python run_session.py           # small batch (fast, good for routine use)
    python run_session.py --full    # analyze your whole unanalyzed archive instead
"""

import argparse
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent


def run_step(args, label):
    print(f"\n{label}...")
    result = subprocess.run([sys.executable, str(HERE / args[0])] + args[1:])
    if result.returncode != 0:
        print(f"\nSomething went wrong during \"{label}\". Scroll up to see what it said, "
              f"then check the manual's troubleshooting section.")
        return False
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true",
                         help="analyze your whole unanalyzed archive instead of a small batch")
    args = parser.parse_args()

    analyze_args = ["analyze_batch.py"] if args.full else ["analyze_batch.py", "--limit", "20"]

    steps = [
        (["fetch.py"], "Pulling your games from chess.com"),
        (analyze_args, "Running the engine over your games"),
        (["detect.py", "--write"], "Finding your real mistakes"),
        (["clock_patterns.py", "--write"], "Checking your clock-usage patterns"),
        (["drills.py", "--write"], "Building your practice drills"),
        (["build_board.py"], "Building your drill board"),
    ]
    for step_args, label in steps:
        if not run_step(step_args, label):
            print("Stopped early -- fix the issue above, then run this again.")
            return

    print("\nAll done! Open projects/chess/drill-board.html in your browser to see your "
          "updated drills.")


if __name__ == "__main__":
    main()
