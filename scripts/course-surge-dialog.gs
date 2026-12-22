/** @OnlyCurrentDoc */
// Test copy only. Paste the generated file into a new, blank spreadsheet named
// Course Surge Test. Run setup, then use the Sheet menu. Never deploy this as a web app.
function onOpen() {
  SpreadsheetApp.getUi().createMenu("Surge test")
    .addItem("Start 32 test submissions", "startSyntheticRun").addToUi();
}

function runCourseSurgeTest() {
  var book = SpreadsheetApp.getActiveSpreadsheet();
  if (!book || book.getName() !== "Course Surge Test" || book.getSheets().length !== 1 ||
      book.getSheets()[0].getLastRow() !== 0) {
    throw new Error("Use a new blank spreadsheet named Course Surge Test.");
  }
  var first = book.getSheets()[0];
  first.appendRow(["Timestamp","First Name","Student ID","Country"]);
  feedbackSheet_(book, true);
  getCompletionSheet_();
  getReviewSheet_();
  SpreadsheetApp.flush();
  PropertiesService.getScriptProperties().setProperty("testBook", book.getId());
}

// Launch from the spreadsheet. A standalone editor tab can lack a UI context.
function startSyntheticRun() {
  var book = testBook_();
  var sheets = book.getSheets();
  if (sheets.length !== 4 || sheets.some(function(sheet) { return sheet.getLastRow() !== 1; }) ||
      !book.getSheetByName(COMPLETIONS_SHEET_NAME) || !book.getSheetByName(REVIEWS_SHEET_NAME) ||
      !feedbackSheet_(book, false)) throw new Error("Expected four empty test tabs with headers.");
  var output = HtmlService.createHtmlOutput(`
    <p id="status" role="status">Running 32 synthetic submissions in four waves…</p>
    <script>
      const statusLine = document.getElementById("status");
      const started = Date.now();
      function submit(i) {
        return new Promise((resolve,reject) => google.script.run
          .withSuccessHandler(resolve).withFailureHandler(reject).syntheticSubmission(i));
      }
      async function run() {
        const spans = [];
        for (let i=0; i<32; i+=8) {
          spans.push(...await Promise.all(Array.from({length:8},(_,j)=>submit(i+j))));
        }
        const peak = Math.max(...spans.map(x=>spans.filter(y=>y.start<=x.start && y.end>x.start).length));
        if (peak < 2) throw Error("No server overlap observed.");
        statusLine.textContent="Checking rows…";
        return new Promise((resolve,reject)=>google.script.run
          .withSuccessHandler(result=>resolve(result+" Peak overlap "+peak+".")).withFailureHandler(reject).verifySyntheticRows());
      }
      run().then(result=>statusLine.textContent=result+" Elapsed "+((Date.now()-started)/1000).toFixed(1)+" s.")
        .catch(error=>statusLine.textContent="FAILED. "+error.message);
    </script>`).setWidth(430).setHeight(160);
  SpreadsheetApp.getUi().showModalDialog(output, "Course surge test");
}

function testBook_() {
  var book = SpreadsheetApp.getActiveSpreadsheet();
  if (!book || book.getName() !== "Course Surge Test" ||
      PropertiesService.getScriptProperties().getProperty("testBook") !== book.getId()) {
    throw new Error("Start in the isolated test sheet.");
  }
  return book;
}

function syntheticSubmission(i) {
  var start = Date.now();
  testBook_();
  if (!Number.isInteger(i) || i < 0 || i >= 32) throw new Error("Invalid sample.");
  var n = Math.floor(i / 8), studentId = "synthetic-student-" + n;
  var data = { studentId: studentId, firstName: "Sample", country: "Canada",
    registrationVersion: 2, completionPayloadVersion: 3, score: 88, courseVersion: "test",
    completionId: studentId+"-v1", reviewId: studentId+"-review", usefulnessRating: 4,
    reportId: "synthetic-report-"+n, clientId: "synthetic-client-"+n,
    lessonId: "resources", lessonTitle: "Resources", message: "Synthetic feedback "+n };
  [recordEnrollment_, recordCompletion_, recordLessonFeedback_, recordReview_][i % 4](data);
  return {start: start, end: Date.now()};
}

function verifySyntheticRows() {
  var book = testBook_();
  var checks = [[book.getSheets()[0],3],[book.getSheetByName(COMPLETIONS_SHEET_NAME),7],
    [book.getSheetByName(FEEDBACK_SHEET_NAME),2],[book.getSheetByName(REVIEWS_SHEET_NAME),3]];
  checks.forEach(function(pair) {
    var sheet = pair[0];
    if (sheet.getLastRow() !== 5 || new Set(sheet.getRange(2,pair[1],4,1).getValues().flat()).size !== 4) {
      throw new Error("Check the synthetic rows.");
    }
  });
  return "PASS. Four distinct records on each of four tabs.";
}
