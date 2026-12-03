# API Test Case Documentation

## Project

AI-Powered Hosting Support Assistant

## Testing Details

- **Application:** AI Hosting Support Assistant
- **API Testing Tool:** Swagger UI
- **Base URL:** http://127.0.0.1:8000
- **Test Environment:** Local development
- **Testing Type:** Functional API Testing, Negative Testing, Input Validation Testing

---

## 1. Health API – GET /health

### TC-HEALTH-001: Verify health endpoint returns successful response

- **Precondition:** Application is running.
- **Method:** GET
- **Endpoint:** `/health`
- **Steps:**
  1. Open Swagger UI.
  2. Select GET `/health`.
  3. Click Try it out.
  4. Click Execute.
- **Expected Result:**
  - HTTP status code should be 200.
  - Response should indicate that the application is healthy.
  - Response should contain the expected status and message.
  - Response content type should be JSON.
- **Actual Result:** Response returned HTTP 200 with the expected JSON data.
- **Status:** PASS

---

## 2. Chat API – POST /chat

### TC-CHAT-001: Verify SSL-related question

- **Precondition:** Application is running.
- **Method:** POST
- **Endpoint:** `/chat`
- **Test Data:**
  ```json
  {
    "question": "How can I enable SSL?"
  }
  ```
- **Steps:**
  1. Open POST `/chat` in Swagger UI.
  2. Click Try it out.
  3. Enter the test data.
  4. Click Execute.
- **Expected Result:**
  - HTTP status code should be 200.
  - Response should contain SSL-related instructions.
- **Actual Result:** Response returned HTTP 200 with SSL-related instructions.
- **Status:** PASS

### TC-CHAT-002: Verify domain-related question

- **Method:** POST
- **Endpoint:** `/chat`
- **Test Data:**
  ```json
  {
    "question": "How do I connect my domain?"
  }
  ```
- **Expected Result:**
  - HTTP status code should be 200.
  - Response should contain domain configuration instructions, including DNS information.
- **Actual Result:** Response returned HTTP 200 with domain and DNS-related instructions.
- **Status:** PASS

### TC-CHAT-003: Verify password-related question

- **Method:** POST
- **Endpoint:** `/chat`
- **Test Data:**
  ```json
  {
    "question": "How can I reset my password?"
  }
  ```
- **Expected Result:**
  - HTTP status code should be 200.
  - Response should contain password reset instructions.
- **Actual Result:** Response returned HTTP 200 with password reset instructions.
- **Status:** PASS

### TC-CHAT-004: Verify unsupported question handling

- **Method:** POST
- **Endpoint:** `/chat`
- **Test Data:**
  ```json
  {
    "question": "How do I configure my email?"
  }
  ```
- **Expected Result:**
  - HTTP status code should be 200.
  - Application should return the predefined fallback response when it cannot answer the question.
- **Actual Result:** Application returned the fallback response.
- **Status:** PASS

### TC-CHAT-005: Verify rejection of short questions

- **Method:** POST
- **Endpoint:** `/chat`
- **Test Data:**
  ```json
  {
    "question": "Hi"
  }
  ```
- **Expected Result:**
  - HTTP status code should be 422.
  - Request should be rejected because the question is shorter than the minimum allowed length.
- **Actual Result:** Application returned HTTP 422.
- **Status:** PASS

### TC-CHAT-006: Verify rejection of empty questions

- **Method:** POST
- **Endpoint:** `/chat`
- **Test Data:**
  ```json
  {
    "question": ""
  }
  ```
- **Expected Result:**
  - HTTP status code should be 422.
  - Request should be rejected because the question is empty.
- **Actual Result:** Application returned HTTP 422.
- **Status:** PASS

### TC-CHAT-007: Verify rejection when question field is missing

- **Method:** POST
- **Endpoint:** `/chat`
- **Test Data:**
  ```json
  {}
  ```
- **Expected Result:**
  - HTTP status code should be 422.
  - Request should be rejected because the required question field is missing.
- **Actual Result:** Application returned HTTP 422.
- **Status:** PASS

### TC-CHAT-008: Verify rejection of invalid question data type

- **Method:** POST
- **Endpoint:** `/chat`
- **Test Data:**
  ```json
  {
    "question": 12345
  }
  ```
- **Expected Result:**
  - HTTP status code should be 422.
  - Request should be rejected because the question must be a string.
- **Actual Result:** Application returned HTTP 422.
- **Status:** PASS

---

## 3. Negative API Testing

### TC-API-001: Verify handling of an unknown endpoint

- **Precondition:** Application is running.
- **Method:** GET
- **Endpoint:** `/invalid-endpoint`
- **Steps:**
  1. Open Swagger UI or send a GET request to the endpoint.
  2. Execute the request.
- **Expected Result:**
  - HTTP status code should be 404.
  - Response should indicate that the requested endpoint was not found.
- **Actual Result:** Application returned HTTP 404 with a Not Found response.
- **Status:** PASS

---

## 4. Test Execution Summary

| Category                  |  Total |
| ------------------------- | -----: |
| Health API                |      1 |
| Chat API functional tests |      4 |
| Chat API validation tests |      4 |
| Unknown endpoint test     |      1 |
| **Total test cases**      | **10** |
| **Passed**                | **10** |
| **Failed**                |  **0** |

**Overall Result:** PASS

**Note:** These results represent the manual Swagger test execution. Automated Pytest coverage is maintained separately in the `qa/api_tests/` directory.
