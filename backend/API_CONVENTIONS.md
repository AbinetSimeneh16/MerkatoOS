# MerkatoOS API Conventions



**Version:** 1.0  

**API prefix:** `/api/v1`



This document defines the API standards that all MerkatoOS backend contributors must follow.



## 1. URL Naming



- Use lowercase letters.

- Use plural nouns for resource names.

- Separate words with hyphens when necessary.

- Use resource IDs to identify individual records.

- Avoid verbs in resource URLs.



Examples:



| Operation | Method | Endpoint |

|---|---|---|

| List products | GET | `/api/v1/products` |

| Get product | GET | `/api/v1/products/{product_id}` |

| Create product | POST | `/api/v1/products` |

| Update product | PATCH | `/api/v1/products/{product_id}` |

| Delete product | DELETE | `/api/v1/products/{product_id}` |



## 2. HTTP Methods



- `GET`: Retrieve resources.

- `POST`: Create resources.

- `PUT`: Replace a resource.

- `PATCH`: Partially update a resource.

- `DELETE`: Delete a resource.



## 3. HTTP Status Codes



| Status | Usage |

|---|---|

| 200 | Successful request |

| 201 | Resource created |

| 204 | Successful deletion with no response body |

| 400 | Invalid request |

| 401 | Authentication required or invalid |

| 403 | Authenticated user lacks permission |

| 404 | Resource not found |

| 409 | Duplicate or conflicting data |

| 422 | Request validation failed |

| 500 | Unexpected server error |



## 4. JSON Responses



Use JSON for request and response bodies.



Example successful response:



```json

{

  "id": "123",

  "name": "Sugar",

  "price": 120.00

}

```



Use FastAPI's standard error response format:



```json

{

  "detail": "Product not found."

}

```



Do not introduce different response formats across modules without team agreement.



## 5. Pagination



List endpoints should support pagination using:



- `page`: Page number, starting at 1.

- `page_size`: Number of records per page.



Example:



`GET /api/v1/products?page=1&page_size=20`



Response:



```json

{

  "items": [],

  "total": 45,

  "page": 1,

  "page_size": 20,

  "pages": 3

}

```



## 6. Authentication and Authorization



- Protected endpoints must require authentication.

- Use JWT bearer tokens.

- Return `401` when authentication is missing or invalid.

- Return `403` when an authenticated user lacks permission.

- Never expose password hashes, JWT secrets, or private credentials in API responses.



## 7. Multi-Business Tenant Isolation



All business-owned data must be isolated by business.



Every business-owned database record must be associated with a `business_id`.



Before accessing business data:



1\. Authenticate the user.

2\. Verify active membership in the requested business.

3\. Verify the business is active.

4\. Filter database queries by the authorized `business_id`.



Never trust a frontend-provided business ID without verifying membership.



A user belonging to one business must never access another business's records unless explicitly authorized.



## 8. Validation



- Use Pydantic schemas for request validation.

- Use SQLAlchemy models for database persistence.

- Validate required fields and data types.

- Normalize email addresses before storing or comparing them.

- Do not expose internal database errors to API clients.



## 9. Naming Conventions



- Python variables and functions: `snake_case`

- Python classes: `PascalCase`

- Database tables and columns: `snake_case`

- JSON properties: `snake_case`

- URL resource names: lowercase plural nouns



## 10. Backend Architecture



Keep responsibilities separated:



- `api/endpoints/`: HTTP routes and request handling.

- `schemas/`: Request and response validation.

- `services/`: Business logic.

- `models/`: SQLAlchemy database models.

- `database/`: Database connection and sessions.

- `core/`: Application configuration and security.

- `api/dependencies.py`: Shared API dependencies and authorization.



## 11. Team Agreement



All contributors should follow this document when implementing their modules.



If a convention needs to change, discuss it with the backend team and update this document so that everyone follows the same standard.


