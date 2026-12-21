"""Start the School Management System:  python run.py   (add --demo to load sample data)"""
import argparse, sys

if sys.version_info < (3, 8):
    sys.exit("Python 3.8 or newer is required.")

from app.server import main
from app.db import init_db

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="School Management System")
    p.add_argument("--host", default="127.0.0.1", help="use 0.0.0.0 to let other computers on the school network connect")
    p.add_argument("--port", type=int, default=8000)
    p.add_argument("--demo", action="store_true", help="load sample classes, teachers, students and results")
    p.add_argument("--quiet", action="store_true", help="hide request logs")
    a = p.parse_args()
    if a.demo:
        init_db()
        from app.demo import seed_demo
        seed_demo()
    main(a.host, a.port)
