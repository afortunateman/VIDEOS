"""Admin commands.

  python -m app.cli create-firm "Sharma & Associates" ca@example.com 'password'
  python -m app.cli create-firm           # asks for the details instead
  python -m app.cli rotate-key ca@example.com
  python -m app.cli send-digests          # for an external cron instead of the built-in scheduler
"""
import sys

from sqlalchemy import select

from . import digest
from .db import firms, make_engine


def main(argv: list[str]) -> int:
    from .main import create_firm, rotate_api_key
    engine = make_engine()
    if argv == ["create-firm"]:
        import getpass
        name = input("Firm name: ").strip()
        email = input("Your email (dashboard login + daily summary): ").strip()
        pwd = getpass.getpass("Choose a dashboard password: ")
        argv = ["create-firm", name, email, pwd]
    if len(argv) == 4 and argv[0] == "create-firm":
        _, key = create_firm(engine, argv[1], argv[2], argv[3])
        print(f"Firm created. Helper API key (shown once, paste it into the helper):\n{key}")
    elif len(argv) == 2 and argv[0] == "rotate-key":
        with engine.connect() as c:
            fid = c.scalar(select(firms.c.id).where(firms.c.email == argv[1].lower()))
        if not fid:
            print("No firm with that email")
            return 1
        print(rotate_api_key(engine, fid))
    elif argv == ["send-digests"]:
        digest.send_all(engine)
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
