import argparse

from db.insert_players import main as insert_players
from db.insert_tournaments import main as insert_tournaments
from db.insert_matches import main as insert_matches


def main():
    parser = argparse.ArgumentParser(description="Update all core data")
    parser.add_argument("--skip-players", action="store_true")
    parser.add_argument("--skip-tournaments", action="store_true")
    parser.add_argument("--skip-matches", action="store_true")
    parser.add_argument("--dry-run", action="store_true", help="Fetch but skip DB writes")
    args = parser.parse_args()

    if not args.skip_players and not args.dry_run:
        insert_players()
    if not args.skip_tournaments and not args.dry_run:
        insert_tournaments()
    if not args.skip_matches and not args.dry_run:
        insert_matches()


if __name__ == "__main__":
    main()
