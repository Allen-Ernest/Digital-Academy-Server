import requests
from requests.exceptions import HTTPError, Timeout
from ...campus.models import Campus

def get_campuses():
    url = 'http://localhost:5000/api/campuses' #use dns
    
    try:
        response = requests.get(url, timeout=60)
        response.raise_for_status()
        campuses = response.json()
        
    except Timeout:
        print("The request timed out. Please try again later.")
    
    except HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    
    except Exception as err:
        print(f"An error occurred: {err}")
    
    else:
        print("Successfully retrieved campuses:")
        for campus in campuses:
            print(f"Campus Name: {campus['name']}, Location: {campus['location']}")
    
    finally:
        print("Request completed.")