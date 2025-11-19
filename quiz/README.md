# Dengue MCQ Quiz - Google Forms Integration

This Google Apps Script creates a comprehensive MCQ quiz on Dengue Epidemiology and Control, and automatically generates a Google Form with the quiz questions.

## Features

- 15 comprehensive MCQ questions on dengue fever
- Automatic Google Form creation with quiz mode enabled
- Instant feedback for each question
- Scoring system with explanations
- Integration with Google Sheets and web apps

## How to Use

### Method 1: Google Apps Script (Standalone)

1. Open [Google Apps Script](https://script.google.com)
2. Create a new project
3. Copy the contents of `dengue_mcq_quiz.js` into the script editor
4. Save the project
5. Run the `createGoogleForm()` function from the script editor
6. The function will return the Google Form URL

### Method 2: Google Sheets Integration

1. Open Google Sheets
2. Go to Extensions > Apps Script
3. Copy the script content
4. Add a custom menu or button to call `createQuizForm()`
5. The function will create the form and display the URL in a dialog

### Method 3: Web App Deployment

1. In Apps Script, go to Deploy > New deployment
2. Select type "Web app"
3. Set "Execute as" to your account
4. Set "Who has access" to "Anyone" or "Anyone with Google account"
5. Deploy and get the web app URL
6. Access the URL to trigger form creation via HTTP POST

## Functions

### `createGoogleForm()`
Creates a new Google Form with all quiz questions and returns the form URL.

**Returns:**
```javascript
{
  success: true,
  formUrl: "https://docs.google.com/forms/...",
  formId: "form_id_here",
  message: "Google Form created successfully!"
}
```

### `createQuizForm()`
Creates the form and shows results in Google Sheets UI.

### `getFormUrl(formId)`
Retrieves the URL of an existing form by its ID.

### `gradeQuiz(responses)`
Grades quiz responses and provides detailed feedback.

## Quiz Configuration

- **Title:** Dengue Epidemiology and Control - MCQ Quiz
- **Questions:** 15 multiple-choice questions
- **Passing Score:** 70%
- **Topics Covered:**
  - Transmission
  - Virology
  - Clinical Features
  - Treatment
  - Pathogenesis
  - Diagnosis
  - Prevention
  - Epidemiology
  - Control Measures

## Sample Usage

```javascript
// Create the quiz form
const result = createGoogleForm();
if (result.success) {
  console.log("Form URL:", result.formUrl);
  // Share this URL with students
}

// Grade responses (example)
const responses = [2, 3, 1, 1, 1, 1, 1, 1, 1, 0, 2, 2, 1, 3, 0];
const grade = gradeQuiz(responses);
console.log("Score:", grade.score + "%");
```

## Requirements

- Google Account
- Google Apps Script enabled
- Appropriate permissions for creating forms

## Notes

- Each form creation generates a new unique form
- Forms are created in quiz mode with automatic grading
- Students receive instant feedback after each question
- Form responses can be viewed and analyzed in Google Forms
