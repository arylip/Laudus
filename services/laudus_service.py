import requests
from config.laudus_config import url, default_headers, payload

# Global variable to store the authentication token
_token = None

def login():
    """
    Authenticates with the Laudus API and retrieves a Bearer token.
    Caches the token in a global variable for subsequent requests.
    """
    global _token
    if _token is None:
        try:
            # Perform POST request to login endpoint
            response = requests.post(url, json=payload, headers=default_headers)
            response.raise_for_status()
            data = response.json()
            # Extract and store the token
            _token = data['token']
        except Exception as e:
            print(f"Error al iniciar sesión: {e}")
    return _token

def get_info_API(url, params=None, retry=True):
    """
    Performs a GET query to the given Laudus API endpoint using the cached token.
    If the token is expired (401), it retries the request once after logging in again.
    """
    token = login()
    headers = {
        **default_headers,
        'Authorization': f'Bearer {token}'
    }
    try:
        # Perform GET request with the provided URL and optional parameters
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        data = response.json()
        return data
    except Exception as e:
        # If unauthorized, it may be an expired token
        if response.status_code == 401:
            global _token
            _token = None
        # Retry the request once if it failed
        if retry:
            return get_info_API(url, params, retry=False)
        print(f"Error al obtener información: {e}")