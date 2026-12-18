"""Run with python3 workshop.py. All records live in memory."""
import sqlite3

EVENTS = [(7, "opened"), (7, "closed"), (8, "opened")]
UPDATES = [("A", 2, "paid"), ("A", 2, "paid"), ("A", 1, "open")]


def counts(events):
    db = sqlite3.connect(":memory:")
    try:
        db.executescript("""
            CREATE TABLE tickets(id INTEGER PRIMARY KEY);
            INSERT INTO tickets VALUES (7), (8);
            CREATE TABLE events(ticket_id INTEGER, action TEXT);
        """)
        db.executemany("INSERT INTO events VALUES (?, ?)", events)
        return db.execute("""
            SELECT count(*), count(DISTINCT tickets.id)
            FROM tickets JOIN events ON tickets.id = events.ticket_id
        """).fetchone()
    finally:
        db.close()


def latest(updates):
    state = {}
    for invoice, revision, status in updates:
        if invoice not in state or revision > state[invoice][0]:
            state[invoice] = (revision, status)
    return state


if __name__ == "__main__":
    print("Joined rows, distinct tickets with events:", counts(EVENTS))
    print("Latest invoice state:", latest(UPDATES))
