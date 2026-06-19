import sqlite3
from pprint import pprint
import re

DB_FILE = "froggyquotes.db"

con = sqlite3.connect(DB_FILE)
cur = con.cursor()

## Create tables

cur.execute("""CREATE TABLE IF NOT EXISTS filters ( 
	filterid INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
	filter TEXT NOT NULL
);
""")

cur.execute("""CREATE TABLE IF NOT EXISTS rarity (
	rareid INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
	rare TEXT NOT NULL
);
""")

cur.execute("""CREATE TABLE IF NOT EXISTS humidity (
	humidid INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
	humid INTEGER NOT NULL
);
""")

cur.execute("""CREATE TABLE IF NOT EXISTS quotes (
	quoteid INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
	quote TEXT NOT NULL,
    filterid INTEGER,
    rareid INTEGER,
    FOREIGN KEY(filterid) REFERENCES filters(filterid),
    FOREIGN KEY(rareid) REFERENCES rarity(rareid)
);
""")

cur.execute("""CREATE TABLE IF NOT EXISTS frogs (
	frogid INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
    name_de TEXT NOT NULL,
	name_lat TEXT NOT NULL,
    appearance TEXT NOT NULL,
    habitat TEXT NOT NULL,
    humidid INTEGER,
	lifespan INTEGER NOT NULL,
	jump_distance REAL NOT NULL,
	size REAL NOT NULL,
	weight REAL NOT NULL,
	breeding_season TEXT NOT NULL,
	distribution TEXT NOT NULL,
    is_toxic INTEGER NOT NULL DEFAULT 0 CHECK(is_toxic IN (0,1)),
	rareid INTEGER,
    image TEXT NOT NULL,
    FOREIGN KEY(rareid) REFERENCES rarity(rareid),
    FOREIGN KEY(humidid) REFERENCES humidity(humidid)
);
""")

cur.execute("""CREATE TABLE IF NOT EXISTS humidity_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    value INTEGER,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);
""")