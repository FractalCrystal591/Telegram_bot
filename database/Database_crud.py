from utils.CRUD import CRUDInterface
from .common.models import User, Joke, db

db.connect()
db.create_tables([User, Joke])

crud = CRUDInterface()


if __name__ == "__main__":
    crud()
