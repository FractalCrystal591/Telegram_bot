import datetime

from peewee import *

db = SqliteDatabase("History.db")


class ModelBase(Model):
    class Meta:
        database = db

class User(ModelBase):
    id = PrimaryKeyField()
    title = CharField()
    first = CharField()
    last = CharField()
    full_name = CharField()
    gender = CharField()
    nationality = CharField()
    age = CharField()
    date_of_birth = CharField()
    country = CharField()
    state = CharField()
    city = CharField()
    location = CharField()
    postcode = CharField()
    coordinates = CharField()
    timezone = CharField()
    email = CharField()
    registered = CharField()
    phone = CharField()
    cell = CharField()
    picture = TextField()
    date_time = DateTimeField(default=datetime.datetime.now)



class Joke(ModelBase):
    id = PrimaryKeyField()
    setup = CharField()
    punchline = CharField()
    date_time = DateTimeField(default=datetime.datetime.now)



