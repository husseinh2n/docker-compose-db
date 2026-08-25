import time
import requests
import pytest
import subprocess

@pytest.fixture(scope="session", autouse=True)
def docker_compose_lifecycle():
    """
    Setup and Teardown fixture for the Docker Compose environment.
    Starts the containers before tests run and stops them afterward.
    """
    # Setup: Build and start containers in the background
    subprocess.run(["docker", "compose", "up", "-d", "--build"], check=True)
    
    # Wait for the Flask application to become responsive
    url = "http://localhost:5000"
    max_retries = 15
    for i in range(max_retries):
        try:
            response = requests.get(url)
            if response.status_code < 500:
                break
        except requests.exceptions.ConnectionError:
            pass
        time.sleep(2)
    else:
        # If containers don't start in time, print logs for debugging and fail
        subprocess.run(["docker", "compose", "logs"])
        pytest.fail("Flask application failed to start within the timeout period.")

    yield  # This is where the testing happens

    # Teardown: Stop and remove containers and networks
    subprocess.run(["docker", "compose", "down", "-v"], check=True)