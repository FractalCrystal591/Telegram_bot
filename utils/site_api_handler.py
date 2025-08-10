
from database.common.models import Joke, User
import requests


def _make_response(url: str,
                  timeout=2, success=200):

    response = requests.get(url, timeout=timeout)


    if response.status_code == success:
        return response

    return None


def _get_custom_user(url: str, results: int, gender: str, nat: str,
                     func=_make_response):
    url += f"?results={results}&gender={gender}&nat={nat}"
    response = func(url)
    data = response.json()
    if response is None:
        return []

    result = []

    for user in data['results']:
        title = user['name']['title']
        first = user['name']['first']
        last = user['name']['last']
        full_name = f"{user['name']['title']} {user['name']['first']} {user['name']['last']}"

        gender = user["gender"]
        nationality = user["nat"]

        country = user["location"]["country"],
        state = user["location"]["state"],
        city = user["location"]["city"],
        location = user["location"]
        postcode = user["location"]["postcode"]

        coordinates = user["location"]["coordinates"]

        timezone = user["location"]["timezone"]

        email = user["email"]
        # login = user["login"]
        dob = user["dob"]
        registered = user["registered"]
        phone = user["phone"]
        cell = user["cell"]

        picture = user["picture"]["large"]

        result.append(

            f"Title - {title}\n"
            f"First Name - {first}\n"
            f"Last Name - {last}\n"
            f"Full Name - {full_name}\n"
            f"Gender - {gender}\n"
            f"Nationality - {nationality}\n"

            f"Date of birth {dob['date']}\n"
            f"Age - {dob['age']}\n\n"

            f"Street: {location['street']['name']} {location['street']['number']}\n"
            f"City - {city[0]}\n"
            f"State - {state[0]}\n"
            f"Country - {country[0]}\n"
            f"Postcode - {postcode}\n\n"

            f"Email - {email}\n"

            f"\nRegistered\n"
            f"Date - {registered['date']}\n"

            f"\nPhone - {phone}\n"
            f"Cell - {cell}\n"

            f"Latitude: {coordinates['latitude']}"
            f"\nLongitude: {coordinates['longitude']}\n\n"

            f"Timezone: {timezone['offset']}"
            f"\nDescription: {timezone['description']}\n\n"

            # f"\nLogin\n"
            # f"Uuid: {login['uuid']}\n"
            # f"Username: {login['username']}\n"
            # f"Password: {login['password']}\n"
            # f"Salt: {login['salt']}\n"
            # f"Md5: {login['md5']}\n"
            # f"Sha1: {login['sha1']}\n"
            # f"Sha256: {login['sha256']}\n"                                  

            f"\nPhoto - {picture}\n"
        )

        user = User.create(
            title=title,
            first=first,
            last=last,
            full_name=full_name,
            date_of_birth=dob['date'],
            age=dob['age'],
            gender=gender,
            nationality=nationality,
            country=country[0],
            state=state[0],
            city=city[0],
            location=location['street']['name'] + " " + str(location['street']['number']),
            postcode=postcode,
            coordinates=coordinates['latitude'] + " " + coordinates['longitude'],
            timezone=timezone['offset'],
            description=timezone['description'],
            email=email,
            registered=registered['date'],
            phone=phone,
            cell=cell,
            picture=picture,
        )
        user.save()

    return result


def _get_random_user(url: str, func=_make_response):
    response = func(url)
    data = response.json()

    result = []

    for user in data['results']:
        title = user['name']['title']
        first = user['name']['first']
        last = user['name']['last']

        full_name = f"{user['name']['title']} {user['name']['first']} {user['name']['last']}"

        gender = user["gender"]
        nationality = user["nat"]

        country = user["location"]["country"],
        state = user["location"]["state"],
        city = user["location"]["city"],
        location = user["location"]
        postcode = user["location"]["postcode"]

        coordinates = user["location"]["coordinates"]

        timezone = user["location"]["timezone"]

        email = user["email"]
        # login = user["login"]
        dob = user["dob"]
        registered = user["registered"]
        phone = user["phone"]
        cell = user["cell"]

        picture = user["picture"]["large"]

        result.append(

            f"Title - {title}\n"
            f"First Name - {first}\n"
            f"Last Name - {last}\n"
            f"Full Name - {full_name}\n"
            f"Gender - {gender}\n"
            f"Nationality - {nationality}\n"

            f"Date of birth {dob['date']}\n"
            f"Age - {dob['age']}\n\n"

            f"Street: {location['street']['name']} {location['street']['number']}\n"
            f"City - {city[0]}\n"
            f"State - {state[0]}\n"
            f"Country - {country[0]}\n"
            f"Postcode - {postcode}\n\n"

            f"Email - {email}\n"

            f"\nRegistered\n"
            f"Date - {registered['date']}\n"

            f"\nPhone - {phone}\n"
            f"Cell - {cell}\n"

            f"Latitude: {coordinates['latitude']}"
            f"\nLongitude: {coordinates['longitude']}\n\n"

            f"Timezone: {timezone['offset']}"
            f"\nDescription: {timezone['description']}\n\n"

            # f"\nLogin\n"
            # f"Uuid: {login['uuid']}\n"
            # f"Username: {login['username']}\n"
            # f"Password: {login['password']}\n"
            # f"Salt: {login['salt']}\n"
            # f"Md5: {login['md5']}\n"
            # f"Sha1: {login['sha1']}\n"
            # f"Sha256: {login['sha256']}\n"

            f"\nPhoto - {picture}\n"
        )

        user = User.create(
            title=title,
            first=first,
            last=last,
            full_name=full_name,
            date_of_birth=dob['date'],
            age=dob['age'],
            gender=gender,
            nationality=nationality,
            country=country[0],
            state=state[0],
            city=city[0],
            location=location['street']['name'] + " " + str(location['street']['number']),
            postcode=postcode,
            coordinates=coordinates['latitude'] + " " + coordinates['longitude'],
            timezone=timezone['offset'],
            description=timezone['description'],
            email=email,
            registered=registered['date'],
            phone=phone,
            cell=cell,
            picture=picture,
        )
        user.save()

    return result

def _get_random_joke(func=_make_response):
    url="https://official-joke-api.appspot.com/jokes/random"
    get_response = func(url)
    response = get_response.json()


    joke = Joke.create(
        setup=response['setup'],
        punchline=response['punchline'],
    )
    joke.save()

    return response



class SiteApiInterface:
    @staticmethod
    def get_custom_user(url, results, gender, nat):
        return _get_custom_user(url, results, gender, nat)

    @staticmethod
    def get_random_user():
        return _get_random_user

    @staticmethod
    def get_random_joke():
        return _get_random_joke


if __name__ == "__main__":
    _make_response()
    _get_custom_user()
    _get_random_user()
    _get_random_joke()

    SiteApiInterface()