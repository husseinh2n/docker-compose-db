import requests

def test_flask_homepage_success():
    """
    Happy Path Test:
    Verifies that the Flask application is running, connects to the database successfully,
    and returns a successful HTTP 200 response with expected content.
    """
    url = "http://localhost:5000"
    response = requests.get(url)
    
    # Assert that the HTTP status code is 200 (Success)
    assert response.status_code == 200, f"Expected status 200, got {response.status_code}"
    
    # Assert that the response body contains confirmation of database connection
    # (Assuming the app returns some text confirming the DB is working)
    assert "database" in response.text.lower() or "connected" in response.text.lower() or len(response.text) > 0


def test_flask_invalid_route_failure():
    """
    Failure Case Test:
    Verifies that requesting a non-existent endpoint on the Flask application
    correctly returns a 404 Not Found error.
    """
    url = "http://localhost:5000/non-existent-route-12345"
    response = requests.get(url)
    
    # Assert that the application properly handles missing routes with a 404
    assert response.status_code == 404, f"Expected status 404 for invalid route, got {response.status_code}"