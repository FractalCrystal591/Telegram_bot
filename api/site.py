
from config_data.config import SiteSettings
from utils.site_api_handler import SiteApiInterface

site = SiteSettings()

headers = {
	"x-rapidapi-key": site.api_key.get_secret_value(),
	"x-rapidapi-host": site.host_api
}

url = "https://" + site.host_api

site_api = SiteApiInterface()

if __name__ == "__main__":
	site_api()