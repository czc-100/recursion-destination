# API Documentation for /api/v1/time

## Endpoint Overview
The `/api/v1/time` endpoint is designed to manage time-related data. It supports various operations including retrieving, creating, updating, and deleting time entries.

## Available Methods
- **GET**: Retrieve a list of time entries or a specific time entry by ID.
- **POST**: Create a new time entry.
- **PUT**: Update an existing time entry by ID.
- **DELETE**: Remove a time entry by ID.

## Request Formats

### GET /api/v1/time
#### Query Parameters
- `id` (optional): The ID of the time entry to retrieve. Must be a valid UUID.

#### Validation Rules
- If `id` is provided, it must be a valid UUID format.

### POST /api/v1/time
#### Request Body
```json
{
  "description": "string",
  "duration": "integer",
  "start_time": "string (ISO 8601 format)"
}
```

#### Required Parameters
- `description`: A brief description of the time entry. (string, required)
- `duration`: The duration of the time entry in minutes. (integer, required, must be greater than 0)
- `start_time`: The start time of the time entry in ISO 8601 format. (string, required)

#### Validation Rules
- `description` must not be empty.
- `duration` must be a positive integer.
- `start_time` must be a valid ISO 8601 date-time string.

### PUT /api/v1/time
#### Request Body
```json
{
  "id": "string (UUID)",
  "description": "string",
  "duration": "integer",
  "start_time": "string (ISO 8601 format)"
}
```

#### Required Parameters
- `id`: The ID of the time entry to update. (string, required, must be a valid UUID)
- `description`: A brief description of the time entry. (string, optional)
- `duration`: The duration of the time entry in minutes. (integer, optional, must be greater than 0)
- `start_time`: The start time of the time entry in ISO 8601 format. (string, optional)

#### Validation Rules
- If provided, `description` must not be empty.
- If provided, `duration` must be a positive integer.
- If provided, `start_time` must be a valid ISO 8601 date-time string.

### DELETE /api/v1/time
#### Query Parameters
- `id`: The ID of the time entry to delete. Must be a valid UUID.

#### Validation Rules
- `id` must be provided and must be a valid UUID format.

## Expected Responses

### Success Responses
- **GET**: 
  - 200 OK: Returns a list of time entries or a specific time entry.
  
- **POST**: 
  - 201 Created: Returns the created time entry.

- **PUT**: 
  - 200 OK: Returns the updated time entry.

- **DELETE**: 
  - 204 No Content: Indicates that the time entry was successfully deleted.

### Error Responses
- **400 Bad Request**: Indicates that the request was malformed or validation failed.
- **404 Not Found**: Indicates that the specified time entry was not found.
- **500 Internal Server Error**: Indicates an unexpected error occurred on the server.