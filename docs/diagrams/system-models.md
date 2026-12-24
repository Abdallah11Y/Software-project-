# System models
Draft Mermaid diagrams; validate against final deployment.

## Use case
```mermaid
flowchart LR
 Student((Student)) --> Add[Add/search courses]
 Student --> Edit[Edit/delete courses]
 Student --> Rules[Check prerequisites]
 Student --> Plan[Plan semester]
 Student --> Predict[Predict GPA]
 Student --> PDF[Download report]
```
## Class
```mermaid
classDiagram
 class Course {
 +course_code
 +name
 +credit_hours
 +grade
 +get_grade_points()
 }
 class StudentTracker {
 +courses
 +add_course()
 +calculate_gpa()
 }
 class Store {
 +path
 +connection()
 +add()
 +courses()
 +gpa()
 }
 StudentTracker "1" o-- "*" Course
 Store ..> Course
 Store ..> StudentTracker
```
## Sequence (edit)
```mermaid
sequenceDiagram
 actor Student
 participant UI as Streamlit
 participant Feature as edit_course
 participant DB as SQLite
 Student->>UI: Submit edited course
 UI->>Feature: edit_course(store, workspace, ...)
 Feature->>DB: Validate and update scoped record
 DB-->>Feature: Updated row count
 Feature-->>UI: Success or error
 UI-->>Student: Updated GPA
```
## Activity
```mermaid
flowchart TD
 A[Enter course] --> B{Valid inputs?}
 B -->|No| C[Show error]
 B -->|Yes| D[Save scoped record]
 D --> E[Recalculate GPA]
 E --> F[Display result]
```
## Component
```mermaid
flowchart LR
 Browser --> Streamlit
 Streamlit --> Features
 Streamlit --> Common[ui_common]
 Common --> Store[webcore Store]
 Features --> Store
 Store --> Models
 Store --> SQLite
 Features --> ReportLab
```
## Deployment (proposed)
```mermaid
flowchart LR
 Browser --> HTTPS[HTTPS host]
 HTTPS --> App[Single Streamlit container]
 App --> Volume[Persistent SQLite volume]
 GitHub --> CI[GitHub Actions tests]
 CI --> Release[Configured release pipeline]
 Release -.-> App
```
## ERD
```mermaid
erDiagram
 COURSES ||--o| SEMESTER_COURSES : assigned
 SEMESTERS ||--o{ SEMESTER_COURSES : contains
 COURSES {
 string workspace PK
 string code PK
 string name
 int hours
 string grade
 }
 SEMESTERS {
 string workspace PK
 string name PK
 }
 SEMESTER_COURSES {
 string workspace PK
 string code PK
 string semester FK
 }
 PREREQUISITES {
 string workspace PK
 string target PK
 string required PK
 }
```
Prerequisite codes are catalog strings, not foreign keys to completed courses.
