// Google Apps Script for Dengue MCQ Quiz
// This script can be deployed as a Google Form or used in Google Sheets

function createDengueQuiz() {
  // Quiz configuration
  const quizConfig = {
    title: "Dengue Epidemiology and Control - MCQ Quiz",
    description: "Test your knowledge of dengue fever for MBBS 3rd year students",
    timeLimit: 30, // minutes
    passingScore: 70 // percentage
  };

  // MCQ Questions Database
  const questions = [
    {
      question: "What is the primary mode of transmission for dengue virus?",
      options: [
        "A. Person-to-person contact",
        "B. Contaminated water",
        "C. Aedes mosquito bite",
        "D. Airborne droplets"
      ],
      correctAnswer: 2, // Index of correct answer (0-based)
      explanation: "Dengue is transmitted primarily through the bite of infected Aedes mosquitoes, specifically Aedes aegypti and Aedes albopictus.",
      topic: "Transmission"
    },
    {
      question: "How many serotypes of dengue virus exist?",
      options: [
        "A. 1",
        "B. 2",
        "C. 3",
        "D. 4"
      ],
      correctAnswer: 3,
      explanation: "There are four distinct serotypes of dengue virus: DENV-1, DENV-2, DENV-3, and DENV-4.",
      topic: "Virology"
    },
    {
      question: "What is the incubation period for dengue in humans?",
      options: [
        "A. 1-2 days",
        "B. 4-10 days",
        "C. 2-3 weeks",
        "D. 1 month"
      ],
      correctAnswer: 1,
      explanation: "The incubation period for dengue in humans is typically 4-10 days, with a range of 3-14 days.",
      topic: "Clinical Features"
    },
    {
      question: "Which of the following is a warning sign of severe dengue?",
      options: [
        "A. Mild fever",
        "B. Severe abdominal pain",
        "C. Slight rash",
        "D. Mild headache"
      ],
      correctAnswer: 1,
      explanation: "Severe abdominal pain is one of the warning signs of severe dengue, along with persistent vomiting, rapid breathing, bleeding, restlessness, and liver enlargement.",
      topic: "Clinical Features"
    },
    {
      question: "What is the cornerstone of dengue treatment?",
      options: [
        "A. Antiviral medications",
        "B. Fluid management",
        "C. Blood transfusion",
        "D. Surgical intervention"
      ],
      correctAnswer: 1,
      explanation: "Fluid management is the cornerstone of dengue treatment. There are no specific antiviral medications, and treatment is primarily supportive.",
      topic: "Treatment"
    },
    {
      question: "Why should NSAIDs be avoided in dengue patients?",
      options: [
        "A. They cause allergic reactions",
        "B. They increase bleeding risk",
        "C. They worsen fever",
        "D. They interact with acetaminophen"
      ],
      correctAnswer: 1,
      explanation: "NSAIDs like ibuprofen and aspirin should be avoided in dengue because they can increase the risk of bleeding due to their effect on platelet function.",
      topic: "Treatment"
    },
    {
      question: "What is antibody-dependent enhancement (ADE) in dengue?",
      options: [
        "A. Protection against all serotypes",
        "B. Increased risk of severe disease in secondary infection",
        "C. Complete immunity after first infection",
        "D. Vaccine-induced immunity"
      ],
      correctAnswer: 1,
      explanation: "ADE occurs when antibodies from a previous dengue infection enhance the entry of a different serotype into cells, potentially leading to more severe disease.",
      topic: "Pathogenesis"
    },
    {
      question: "Which diagnostic test is the gold standard for acute dengue?",
      options: [
        "A. Complete blood count",
        "B. RT-PCR",
        "C. Blood culture",
        "D. Chest X-ray"
      ],
      correctAnswer: 1,
      explanation: "RT-PCR is the gold standard for diagnosing acute dengue infection as it detects the viral RNA directly.",
      topic: "Diagnosis"
    },
    {
      question: "What is the primary method for preventing dengue?",
      options: [
        "A. Mass vaccination",
        "B. Vector control",
        "C. Personal protective equipment",
        "D. Antibiotic prophylaxis"
      ],
      correctAnswer: 1,
      explanation: "Vector control, including eliminating mosquito breeding sites and using insecticides, is the primary method for preventing dengue transmission.",
      topic: "Prevention"
    },
    {
      question: "Which dengue vaccine is currently available?",
      options: [
        "A. Dengvaxia",
        "B. MMR vaccine",
        "C. Hepatitis B vaccine",
        "D. No vaccine is available"
      ],
      correctAnswer: 0,
      explanation: "Dengvaxia (CYD-TDV) is a live attenuated tetravalent vaccine licensed for use in some countries for individuals aged 6-16 years.",
      topic: "Prevention"
    },
    {
      question: "What is the case fatality rate for dengue with proper treatment?",
      options: [
        "A. 50%",
        "B. 20%",
        "C. <1%",
        "D. 10%"
      ],
      correctAnswer: 2,
      explanation: "With proper treatment and management, the case fatality rate for dengue is less than 1%. Early recognition and fluid management are crucial.",
      topic: "Prognosis"
    },
    {
      question: "Which region reported the highest number of dengue cases in 2024?",
      options: [
        "A. Southeast Asia",
        "B. Africa",
        "C. Americas",
        "D. Europe"
      ],
      correctAnswer: 2,
      explanation: "The Americas region, particularly Brazil and other Latin American countries, reported the highest number of dengue cases in 2024.",
      topic: "Epidemiology"
    },
    {
      question: "What is Integrated Vector Management (IVM)?",
      options: [
        "A. Using only chemical insecticides",
        "B. Combining multiple vector control methods",
        "C. Mass mosquito trapping",
        "D. Biological control only"
      ],
      correctAnswer: 1,
      explanation: "IVM involves combining multiple vector control methods (environmental, chemical, biological) in a coordinated way for sustainable mosquito control.",
      topic: "Control Measures"
    },
    {
      question: "Which of the following is NOT a breeding site for Aedes mosquitoes?",
      options: [
        "A. Flower pots",
        "B. Discarded tires",
        "C. Swimming pools",
        "D. Rivers and lakes"
      ],
      correctAnswer: 3,
      explanation: "Aedes mosquitoes breed in artificial water containers, not in natural water bodies like rivers and lakes. They prefer small, stagnant water collections.",
      topic: "Vector Biology"
    },
    {
      question: "What is the most common clinical presentation of dengue?",
      options: [
        "A. Asymptomatic infection",
        "B. Severe dengue",
        "C. Dengue hemorrhagic fever",
        "D. Dengue shock syndrome"
      ],
      correctAnswer: 0,
      explanation: "Approximately 75% of dengue infections are asymptomatic or produce only mild symptoms. Only a small proportion develop severe disease.",
      topic: "Clinical Features"
    }
  ];

  return {
    config: quizConfig,
    questions: questions
  };
}

// Function to grade quiz responses
function gradeQuiz(responses) {
  const quiz = createDengueQuiz();
  let correct = 0;
  let total = quiz.questions.length;
  let results = [];

  quiz.questions.forEach((q, index) => {
    const userAnswer = responses[index];
    const isCorrect = userAnswer === q.correctAnswer;
    if (isCorrect) correct++;

    results.push({
      question: q.question,
      userAnswer: q.options[userAnswer],
      correctAnswer: q.options[q.correctAnswer],
      isCorrect: isCorrect,
      explanation: q.explanation,
      topic: q.topic
    });
  });

  const score = Math.round((correct / total) * 100);
  const passed = score >= quiz.config.passingScore;

  return {
    score: score,
    correct: correct,
    total: total,
    passed: passed,
    results: results,
    feedback: generateFeedback(score, passed)
  };
}

// Generate personalized feedback
function generateFeedback(score, passed) {
  let feedback = "";

  if (passed) {
    feedback = `Congratulations! You passed with ${score}%. `;
  } else {
    feedback = `You scored ${score}%. You need ${70 - score}% more to pass. `;
  }

  // Topic-specific feedback
  if (score >= 90) {
    feedback += "Excellent knowledge across all topics!";
  } else if (score >= 80) {
    feedback += "Good overall performance. Review challenging topics.";
  } else if (score >= 70) {
    feedback += "Satisfactory. Focus on weak areas for improvement.";
  } else {
    feedback += "Additional study recommended. Review all modules thoroughly.";
  }

  return feedback;
}

// Export quiz data for Google Forms integration
function exportQuizData() {
  const quiz = createDengueQuiz();

  // Format for Google Forms
  const formData = {
    title: quiz.config.title,
    description: quiz.config.description,
    questions: quiz.questions.map(q => ({
      question: q.question,
      type: "MULTIPLE_CHOICE",
      options: q.options,
      correctAnswer: q.correctAnswer
    }))
  };

  return JSON.stringify(formData, null, 2);
}

// Create Google Form and return the form URL
function createGoogleForm() {
  const quiz = createDengueQuiz();

  try {
    // Create a new Google Form
    const form = FormApp.create(quiz.config.title);
    form.setDescription(quiz.config.description);

    // Set form settings
    form.setIsQuiz(true);
    form.setLimitOneResponsePerUser(false);
    form.setCollectEmail(true);

    // Add questions to the form
    quiz.questions.forEach((q, index) => {
      const item = form.addMultipleChoiceItem();
      item.setTitle(`${index + 1}. ${q.question}`);
      item.setChoiceValues(q.options);

      // Set the correct answer for quiz mode
      const choices = item.getChoices();
      const correctChoice = choices[q.correctAnswer];
      item.setPoints(1);
      item.setFeedbackForCorrect(FormApp.createFeedback().setText("Correct! " + q.explanation).build());
      item.setFeedbackForIncorrect(FormApp.createFeedback().setText("Incorrect. " + q.explanation).build());
    });

    // Get the form URL
    const formUrl = form.getPublishedUrl();

    Logger.log('Form created successfully: ' + formUrl);

    return {
      success: true,
      formUrl: formUrl,
      formId: form.getId(),
      message: 'Google Form created successfully!'
    };

  } catch (error) {
    Logger.log('Error creating form: ' + error.toString());

    return {
      success: false,
      error: error.toString(),
      message: 'Failed to create Google Form. Please check your permissions and try again.'
    };
  }
}

// Function to get existing form URL by ID (if form already exists)
function getFormUrl(formId) {
  try {
    const form = FormApp.openById(formId);
    return {
      success: true,
      formUrl: form.getPublishedUrl(),
      formId: formId
    };
  } catch (error) {
    return {
      success: false,
      error: error.toString(),
      message: 'Form not found or access denied.'
    };
  }
}

// Web app function to create form (can be deployed as web app)
function doPost(e) {
  const result = createGoogleForm();

  const output = ContentService
    .createTextOutput(JSON.stringify(result))
    .setMimeType(ContentService.MimeType.JSON);

  return output;
}

// Function to create form from Google Sheets (call this from a custom menu or button)
function createQuizForm() {
  const result = createGoogleForm();

  if (result.success) {
    // Show success message with form URL
    SpreadsheetApp.getUi().alert(
      'Google Form Created Successfully!',
      'Form URL: ' + result.formUrl + '\n\nForm ID: ' + result.formId,
      SpreadsheetApp.getUi().ButtonSet.OK
    );

    // Optionally, write the URL to the active sheet
    const sheet = SpreadsheetApp.getActiveSheet();
    sheet.getRange('A1').setValue('Quiz Form URL:');
    sheet.getRange('B1').setValue(result.formUrl);
    sheet.getRange('A2').setValue('Form ID:');
    sheet.getRange('B2').setValue(result.formId);

  } else {
    // Show error message
    SpreadsheetApp.getUi().alert(
      'Error Creating Form',
      result.message + '\n\nError: ' + result.error,
      SpreadsheetApp.getUi().ButtonSet.OK
    );
  }

  return result;
}

// Usage examples:
// const quiz = createDengueQuiz();
// console.log("Quiz created with", quiz.questions.length, "questions");

// const responses = [2, 3, 1, 1, 1, 1, 1, 1, 1, 0, 2, 2, 1, 3, 0]; // Sample responses
// const result = gradeQuiz(responses);
// console.log("Score:", result.score + "%");
// console.log("Passed:", result.passed);
// console.log("Feedback:", result.feedback);

// To create a Google Form, call:
// const formResult = createGoogleForm();
// if (formResult.success) {
//   console.log("Form created:", formResult.formUrl);
// }
