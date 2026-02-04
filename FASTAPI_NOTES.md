# FastAPI Project Notes & Documentation

## 1. Libraries Used

- **fastapi**: Main framework for building APIs.
- **pydantic**: Data validation and settings management using Python type annotations.
- **typing**: Provides type hints (e.g., Annotated, Literal, Optional).
- **json**: For reading/writing patient data to a JSON file.
- **fastapi.responses.JSONResponse**: For custom JSON responses.

## 2. FastAPI Basics

- **App Initialization**:  
  `app = FastAPI()` creates the FastAPI application instance.

- **Endpoints**:  
  Defined using decorators like `@app.get`, `@app.post`, etc.

- **Request/Response Models**:  
  Use Pydantic models to define the structure and validation of request/response data.

- **Path & Query Parameters**:  
  Use `Path` and `Query` for parameter validation and documentation.

- **Error Handling**:  
  Use `HTTPException` to return custom error responses.

## 3. Pydantic Models

### Patient
Defines the structure for a patient record, with validation and computed fields:
- `id`, `name`, `city`, `age`, `gender`, `height`, `weight`
- Computed fields:
  - `bmi`: Body Mass Index, calculated from height and weight.
  - `verdict`: Health status based on BMI.

### PatientUpdate
For partial updates (PUT), all fields are optional.

## 4. Utility Functions

- **load_data()**: Reads patient data from `patients.json`.
- **save_data(data)**: Writes patient data to `patients.json`.

## 5. API Endpoints

### 1. Root
- **GET /**  
  Returns a welcome message.

### 2. About
- **GET /about**  
  Returns a description of the API.

### 3. View All Patients
- **GET /view**  
  Returns all patient records.

### 4. View Single Patient
- **GET /patient/{patient_id}**  
  Returns data for a specific patient by ID.  
  Returns 404 if not found.

### 5. Sort Patients
- **GET /sort?sort_by=...&order=...**  
  Sorts patients by `height`, `weight`, or `bmi`.  
  `order` can be `asc` or `dsc`.

### 6. Create Patient
- **POST /create**  
  Adds a new patient.  
  Returns 400 if patient ID already exists.

### 7. Update Patient
- **PUT /edit/{patient_id}**  
  Updates an existing patient’s data.  
  Only provided fields are updated.  
  Returns 404 if patient not found.

### 8. Delete Patient
- **DELETE /delete/{patient_id}**  
  Deletes a patient by ID.  
  Returns 404 if patient not found.

## 6. Key FastAPI Concepts Demonstrated

- **Path Parameters**:  
  Used in routes like `/patient/{patient_id}`.

- **Query Parameters**:  
  Used in `/sort` for sorting options.

- **Pydantic Validation**:  
  Ensures data integrity for both creation and update.

- **Computed Fields**:  
  `@computed_field` for dynamic properties in models.

- **Error Handling**:  
  Consistent use of `HTTPException` for error responses.

- **JSON File as Database**:  
  Simple persistence using JSON read/write.

---

## 7. Example Usage

- **Create Patient**:  
  Send a POST request to `/create` with patient data in JSON.

- **Update Patient**:  
  Send a PUT request to `/edit/{patient_id}` with only the fields to update.

- **Sort Patients**:  
  `/sort?sort_by=bmi&order=asc`

---

## 8. Revision Tips

- Review how Pydantic models are used for validation.
- Understand the difference between path and query parameters.
- Practice error handling with `HTTPException`.
- Note how computed fields (`bmi`, `verdict`) are added to models.
- Remember how to read/write JSON for simple data storage.

---

This documentation should serve as a quick reference for revising FastAPI basics, endpoint creation, and related Python concepts.
