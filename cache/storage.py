import sqlite3
from pathlib import Path
import json

from cache.models import CacheItem


class CacheStorage:

    def __init__(self):

        self.db_path = Path("cache/data/cache.db")

        self.db_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.connection = sqlite3.connect(
            self.db_path,
        )

        self.create_table()

    def create_table(self):

        cursor = self.connection.cursor()

        cursor.execute("""

        CREATE TABLE IF NOT EXISTS cache (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            question TEXT,

            answer TEXT,

            steps TEXT,

            embedding TEXT,

            solver TEXT,

            difficulty TEXT,

            verified INTEGER,

            created_at TEXT

        )

        """)

        self.connection.commit()

    def load(self):

        cursor = self.connection.cursor()

        cursor.execute("""

            SELECT

                id,
                question,
                answer,
                steps,
                embedding,
                solver,
                difficulty,
                verified,
                created_at

            FROM cache

        """)

        rows = cursor.fetchall()

        items = []

        for row in rows:

            embedding = None

            if row[4]:

                embedding = json.loads(row[4])

            items.append(

                CacheItem(

                    id=row[0],

                    question=row[1],

                    answer=row[2],

                    steps=row[3].split("\n"),

                    embedding=embedding,

                    solver=row[5],

                    difficulty=row[6],

                    verified=bool(row[7]),

                    created_at=row[8],

                )

            )

        return items

    def save(
        self,
        item: CacheItem,
    ):

        cursor = self.connection.cursor()

        cursor.execute(

            """

            INSERT INTO cache(

                question,
                answer,
                steps,
                embedding,
                solver,
                difficulty,
                verified,
                created_at

            )

            VALUES

            (?, ?, ?, ?, ?, ?, ?, ?)

            """,

            (

                item.question,

                item.answer,

                "\n".join(item.steps),

                json.dumps(item.embedding),

                item.solver,

                item.difficulty,

                int(item.verified),

                item.created_at,

            ),

        )

        self.connection.commit()

        return cursor.lastrowid

    def clear(self):

        cursor = self.connection.cursor()

        cursor.execute(

            "DELETE FROM cache"

        )

        self.connection.commit()