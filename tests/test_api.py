import pytest
import requests

# ==================== GLOBAL CONFIGURATION ====================
BASE_URL = "https://your-api-base-url.com"

COMMON_HEADERS = {
    "Content-Type": "application/json"
}

# ==================== TEST FUNCTIONS ====================
def test_tc001_successful_login_with_valid_credentials_for_verified_user():
    """
    Test ID: TC001
    Name: Successful Login with Valid Credentials for Verified User
    Expected Behavior: The API should return a 200 OK status, a success message, and an authentication token.
    """
    endpoint = "/api/auth/login"
    url = f"{BASE_URL}{endpoint}"
    headers = {
        **COMMON_HEADERS,
        "Content-Type": "application/json"
    }
    payload = {
      "email": "verified.user@example.com",
      "password": "ValidPassword123"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200
    response_data = response.json()
    assert response_data["message"] == "Login successful"
    assert "token" in response_data
    assert isinstance(response_data["token"], str)

def test_tc002_login_attempt_with_incorrect_password():
    """
    Test ID: TC002
    Name: Login Attempt with Incorrect Password
    Expected Behavior: The API should return a 401 Unauthorized status with a generic 'Invalid credentials' error.
    """
    endpoint = "/api/auth/login"
    url = f"{BASE_URL}{endpoint}"
    headers = {
        **COMMON_HEADERS,
        "Content-Type": "application/json"
    }
    payload = {
      "email": "verified.user@example.com",
      "password": "WrongPassword"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 401
    expected_response = {
      "error": "Invalid credentials"
    }
    assert response.json() == expected_response

def test_tc003_login_attempt_with_non_existent_email():
    """
    Test ID: TC003
    Name: Login Attempt with Non-Existent Email
    Expected Behavior: The API should return a 401 Unauthorized status with a generic 'Invalid credentials' error to prevent user enumeration.
    """
    endpoint = "/api/auth/login"
    url = f"{BASE_URL}{endpoint}"
    headers = {
        **COMMON_HEADERS,
        "Content-Type": "application/json"
    }
    payload = {
      "email": "nonexistent.user@example.com",
      "password": "anyPassword"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 401
    expected_response = {
      "error": "Invalid credentials"
    }
    assert response.json() == expected_response

def test_tc004_login_attempt_by_an_unverified_user():
    """
    Test ID: TC004
    Name: Login Attempt by an Unverified User
    Expected Behavior: The API should return a 403 Forbidden status indicating the user account is not verified.
    """
    endpoint = "/api/auth/login"
    url = f"{BASE_URL}{endpoint}"
    headers = {
        **COMMON_HEADERS,
        "Content-Type": "application/json"
    }
    payload = {
      "email": "unverified.user@example.com",
      "password": "CorrectPassword123"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 403
    expected_response = {
      "error": "User account is not verified. Please check your email."
    }
    assert response.json() == expected_response

def test_tc005_login_attempt_with_invalid_email_format():
    """
    Test ID: TC005
    Name: Login Attempt with Invalid Email Format
    Expected Behavior: The API should return a 400 Bad Request status due to input validation failure for the email format.
    """
    endpoint = "/api/auth/login"
    url = f"{BASE_URL}{endpoint}"
    headers = {
        **COMMON_HEADERS,
        "Content-Type": "application/json"
    }
    payload = {
      "email": "invalid-email",
      "password": "anyPassword"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 400
    expected_response = {
      "error": "Invalid email format"
    }
    assert response.json() == expected_response

def test_tc006_login_attempt_with_missing_password_field():
    """
    Test ID: TC006
    Name: Login Attempt with Missing Password Field
    Expected Behavior: The API should return a 400 Bad Request status because a required field (password) is missing.
    """
    endpoint = "/api/auth/login"
    url = f"{BASE_URL}{endpoint}"
    headers = {
        **COMMON_HEADERS,
        "Content-Type": "application/json"
    }
    payload = {
      "email": "verified.user@example.com"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 400
    expected_response = {
      "error": "Password is required"
    }
    assert response.json() == expected_response

def test_tc007_initiate_password_recovery_for_an_existing_user():
    """
    Test ID: TC007
    Name: Initiate Password Recovery for an Existing User
    Expected Behavior: The API should return a 200 OK status with a generic success message to prevent user enumeration.
    """
    endpoint = "/api/auth/recover-password"
    url = f"{BASE_URL}{endpoint}"
    headers = {
        **COMMON_HEADERS,
        "Content-Type": "application/json"
    }
    payload = {
      "email": "verified.user@example.com"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200
    expected_response = {
      "message": "If an account with that email exists, a password reset link has been sent."
    }
    assert response.json() == expected_response

def test_tc008_verify_login_api_response_time():
    """
    Test ID: TC008
    Name: Verify Login API Response Time
    Expected Behavior: The API should respond successfully within 2000ms.
    """
    endpoint = "/api/auth/login"
    url = f"{BASE_URL}{endpoint}"
    headers = {
        **COMMON_HEADERS,
        "Content-Type": "application/json"
    }
    payload = {
      "email": "verified.user@example.com",
      "password": "ValidPassword123"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200
    assert response.elapsed.total_seconds() < 2, f"Response time was {response.elapsed.total_seconds()}s, which is > 2s"

def test_tc009_access_protected_resource_with_expired_session_token():
    """
    Test ID: TC009
    Name: Access Protected Resource with Expired Session Token
    Expected Behavior: The API should return a 401 Unauthorized status with an error message indicating the session has expired.
    """
    url = f"{BASE_URL}/api/dashboard"
    headers = {
        **COMMON_HEADERS,
        "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoiMTIzNDU2Nzg5MCIsIm5hbWUiOiJUZXN0IFVzZXIiLCJpYXQiOjE1MTYyMzkwMjIsImV4cCI6MTUxNjIzOTAyM30.dummy_expired_signature"
    }
    response = requests.get(url, headers=headers)
    assert response.status_code == 401
    expected_response = {
      "error": "Session expired. Please log in again."
    }
    assert response.json() == expected_response

def test_tc010_trigger_rate_limiting_after_multiple_failed_login_attempts():
    """
    Test ID: TC010
    Name: Trigger Rate Limiting After Multiple Failed Login Attempts
    Expected Behavior: After several failed login attempts, the API should return a 429 Too Many Requests status.
    """
    url = f"{BASE_URL}/api/auth/login"
    headers = {
        **COMMON_HEADERS,
        "Content-Type": "application/json"
    }
    request_body = {
      "email": "verified.user@example.com",
      "password": "WrongPassword"
    }
    # Precondition: Make 5 failed attempts to trigger the rate limit
    for _ in range(5):
        requests.post(url, headers=headers, json=request_body)
    
    # This is the 6th attempt which should be rate limited
    response = requests.post(url, headers=headers, json=request_body)
    assert response.status_code == 429
    expected_response = {
      "error": "Too Many Requests. Please try again later."
    }
    assert response.json() == expected_response