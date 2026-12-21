// Complete replacement for the Apps Script web app handler.
//
// The first spreadsheet tab remains the enrollment sheet. New sheets use:
// Timestamp | First Name | Student ID | Country.
// Existing enrollment layouts are read by header, including the old "Certificate?"
// heading for Student ID. No migration is needed for the privacy update.
// Keep all historical rows. New completions leave Last Name blank and use
// the registration nickname. See docs/student-privacy-deployment.md.

var NOTIFICATION_EMAIL = "besmarterthanthetool@gmail.com";
var COMPLETIONS_SHEET_NAME = "Course Completions";
var REVIEWS_SHEET_NAME = "Reviews";
var FEEDBACK_SHEET_NAME = "Lesson Feedback";
var FEEDBACK_HEADERS = ["Submitted At", "Report ID", "Lesson ID", "Lesson", "Message", "Receipt"];
var REPORT_ZONE = "America/Chicago";

// Same country labels as country-select.js. Legacy enrollments may omit country.
var COURSE_COUNTRIES = [
  "United States",
  "Afghanistan",
  "Åland Islands",
  "Albania",
  "Algeria",
  "American Samoa",
  "Andorra",
  "Angola",
  "Anguilla",
  "Antarctica",
  "Antigua & Barbuda",
  "Argentina",
  "Armenia",
  "Aruba",
  "Australia",
  "Austria",
  "Azerbaijan",
  "Bahamas",
  "Bahrain",
  "Bangladesh",
  "Barbados",
  "Belarus",
  "Belgium",
  "Belize",
  "Benin",
  "Bermuda",
  "Bhutan",
  "Bolivia",
  "Bosnia & Herzegovina",
  "Botswana",
  "Bouvet Island",
  "Brazil",
  "British Indian Ocean Territory",
  "British Virgin Islands",
  "Brunei",
  "Bulgaria",
  "Burkina Faso",
  "Burundi",
  "Cambodia",
  "Cameroon",
  "Canada",
  "Cape Verde",
  "Caribbean Netherlands",
  "Cayman Islands",
  "Central African Republic",
  "Chad",
  "Chile",
  "China",
  "Christmas Island",
  "Cocos (Keeling) Islands",
  "Colombia",
  "Comoros",
  "Congo - Brazzaville",
  "Congo - Kinshasa",
  "Cook Islands",
  "Costa Rica",
  "Côte d’Ivoire",
  "Croatia",
  "Cuba",
  "Curaçao",
  "Cyprus",
  "Czechia",
  "Denmark",
  "Djibouti",
  "Dominica",
  "Dominican Republic",
  "Ecuador",
  "Egypt",
  "El Salvador",
  "Equatorial Guinea",
  "Eritrea",
  "Estonia",
  "Eswatini",
  "Ethiopia",
  "Falkland Islands",
  "Faroe Islands",
  "Fiji",
  "Finland",
  "France",
  "French Guiana",
  "French Polynesia",
  "French Southern Territories",
  "Gabon",
  "Gambia",
  "Georgia",
  "Germany",
  "Ghana",
  "Gibraltar",
  "Greece",
  "Greenland",
  "Grenada",
  "Guadeloupe",
  "Guam",
  "Guatemala",
  "Guernsey",
  "Guinea",
  "Guinea-Bissau",
  "Guyana",
  "Haiti",
  "Heard & McDonald Islands",
  "Honduras",
  "Hong Kong SAR China",
  "Hungary",
  "Iceland",
  "India",
  "Indonesia",
  "Iran",
  "Iraq",
  "Ireland",
  "Isle of Man",
  "Israel",
  "Italy",
  "Jamaica",
  "Japan",
  "Jersey",
  "Jordan",
  "Kazakhstan",
  "Kenya",
  "Kiribati",
  "Kuwait",
  "Kyrgyzstan",
  "Laos",
  "Latvia",
  "Lebanon",
  "Lesotho",
  "Liberia",
  "Libya",
  "Liechtenstein",
  "Lithuania",
  "Luxembourg",
  "Macao SAR China",
  "Madagascar",
  "Malawi",
  "Malaysia",
  "Maldives",
  "Mali",
  "Malta",
  "Marshall Islands",
  "Martinique",
  "Mauritania",
  "Mauritius",
  "Mayotte",
  "Mexico",
  "Micronesia",
  "Moldova",
  "Monaco",
  "Mongolia",
  "Montenegro",
  "Montserrat",
  "Morocco",
  "Mozambique",
  "Myanmar (Burma)",
  "Namibia",
  "Nauru",
  "Nepal",
  "Netherlands",
  "New Caledonia",
  "New Zealand",
  "Nicaragua",
  "Niger",
  "Nigeria",
  "Niue",
  "Norfolk Island",
  "North Korea",
  "North Macedonia",
  "Northern Mariana Islands",
  "Norway",
  "Oman",
  "Pakistan",
  "Palau",
  "Palestinian Territories",
  "Panama",
  "Papua New Guinea",
  "Paraguay",
  "Peru",
  "Philippines",
  "Pitcairn Islands",
  "Poland",
  "Portugal",
  "Puerto Rico",
  "Qatar",
  "Réunion",
  "Romania",
  "Russia",
  "Rwanda",
  "Samoa",
  "San Marino",
  "São Tomé & Príncipe",
  "Saudi Arabia",
  "Senegal",
  "Serbia",
  "Seychelles",
  "Sierra Leone",
  "Singapore",
  "Sint Maarten",
  "Slovakia",
  "Slovenia",
  "Solomon Islands",
  "Somalia",
  "South Africa",
  "South Georgia & South Sandwich Islands",
  "South Korea",
  "South Sudan",
  "Spain",
  "Sri Lanka",
  "St. Barthélemy",
  "St. Helena",
  "St. Kitts & Nevis",
  "St. Lucia",
  "St. Martin",
  "St. Pierre & Miquelon",
  "St. Vincent & Grenadines",
  "Sudan",
  "Suriname",
  "Svalbard & Jan Mayen",
  "Sweden",
  "Switzerland",
  "Syria",
  "Taiwan",
  "Tajikistan",
  "Tanzania",
  "Thailand",
  "Timor-Leste",
  "Togo",
  "Tokelau",
  "Tonga",
  "Trinidad & Tobago",
  "Tunisia",
  "Türkiye",
  "Turkmenistan",
  "Turks & Caicos Islands",
  "Tuvalu",
  "U.S. Outlying Islands",
  "U.S. Virgin Islands",
  "Uganda",
  "Ukraine",
  "United Arab Emirates",
  "United Kingdom",
  "Uruguay",
  "Uzbekistan",
  "Vanuatu",
  "Vatican City",
  "Venezuela",
  "Vietnam",
  "Wallis & Futuna",
  "Western Sahara",
  "Yemen",
  "Zambia",
  "Zimbabwe"
];

function doGet(e) {
  var diagnostic = { stage: "request", startedAt: Date.now() };
  try {
    var params = e && e.parameter ? e.parameter : {};
    if (params.action === "enrollment_status") return textResponse_("enrollment-dedup-ready");
    if (params.action === "report_status") return textResponse_("daily-report-v1");
    if (params.action === "privacy_status") return textResponse_("privacy-ready");
    if (params.action === "feedback_status") return textResponse_("feedback-ready");
    if (params.action === "contact_status") return textResponse_("contact-ready");
    if (params.action !== "public_reviews") throw new Error("Unknown action");
    return jsonResponse_(getPublicReviews_(params, diagnostic));
  } catch (error) {
    var code = "REVIEWS_" + diagnostic.stage.toUpperCase() + "_FAILED";
    console.error(JSON.stringify({ operation: "public_reviews", code: code,
      elapsedMs: Date.now() - diagnostic.startedAt,
      detail: String(error && error.stack ? error.stack : error) }));
    // A safe category helps diagnose live failures even when Cloud logs are unavailable.
    // Never send exception text, spreadsheet details, or student data to the browser.
    return jsonResponse_({ error: "Student reviews could not be loaded.", code: code });
  }
}

function getPublicReviews_(params, diagnostic) {
  diagnostic = diagnostic || {};
  diagnostic.stage = "request";
  var cursor = params.cursor ? JSON.parse(params.cursor) : null;
  if (cursor && (!Number.isSafeInteger(cursor.offset) || cursor.offset < 0 ||
      typeof cursor.revision !== "string")) throw new Error("Invalid cursor");
  var entries = [];
  var ratingTotal = 0;
  var ratingSum = 0;
  // Read one snapshot without queuing behind submissions, other readers, or
  // contact emails. Writers serialize with each other and update each review
  // in one range operation, so rating, text, and permission are not split writes.
  // A public read must not create a sheet or change its sharing settings.
  diagnostic.stage = "read";
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(REVIEWS_SHEET_NAME);
  if (sheet) {
    diagnostic.stage = "layout";
    sheet = getReviewSheet_(); // Validate the compact or legacy headers before reading.
    diagnostic.stage = "read";
    var feedbackIndex = sheet.getRange(1, 7).getValues()[0][0] === "Improvement" ? 6 : 10;
    var count = sheet.getLastRow() - 1;
    var rows = count > 0 ? sheet.getRange(2, 1, count, feedbackIndex + 4).getValues() : [];
    diagnostic.stage = "format";
    rows.forEach(function(row, index) {
      // Each saved row is one submission; editing updates that row instead of adding a rating.
      // Aggregate all valid ratings, regardless of written text or publication permission.
      var rating = Number(row[5]);
      if (!Number.isInteger(rating) || rating < 1 || rating > 5) return;
      ratingTotal++;
      ratingSum += rating;
      var permission = clean_(row[feedbackIndex + 2]);
      var text = clean_(row[feedbackIndex + 1]);
      if (!text || (permission !== "anonymous" && permission !== "first_name")) return;
      var submitted = row[0] instanceof Date ? row[0] : new Date(row[0]);
      if (!row[0] || !isFinite(submitted.getTime())) return;
      // Explicit allowlist: never return review/student IDs, private feedback, or entire rows.
      entries.push({ order: index, review: {
        rating: rating,
        text: text,
        submittedAt: submitted.toISOString(),
        name: permission === "first_name" ? (clean_(row[feedbackIndex + 3]) || "Anonymous") : "Anonymous"
      } });
    });
  }
  diagnostic.stage = "format";
  entries.sort(function(a, b) {
    return Date.parse(b.review.submittedAt) - Date.parse(a.review.submittedAt) || b.order - a.order;
  });
  var reviews = entries.map(function(entry) { return entry.review; });
  var ratingSummary = { average: ratingTotal ? ratingSum / ratingTotal : null, total: ratingTotal };
  // Restart pagination if a review was added, edited, or made private between requests.
  // The cursor contains only an offset and a digest of public fields, never private IDs.
  var revision = Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, JSON.stringify({ reviews: reviews, ratingSummary: ratingSummary }))
    .map(function(byte) { return ("0" + ((byte + 256) % 256).toString(16)).slice(-2); }).join("");
  var reset = !!cursor && cursor.revision !== revision;
  var offset = cursor && !reset ? cursor.offset : 0;
  var page = reviews.slice(offset, offset + 20);
  var nextOffset = offset + page.length;
  return {
    reviews: page,
    ratingSummary: ratingSummary,
    nextCursor: nextOffset < reviews.length ? JSON.stringify({ offset: nextOffset, revision: revision }) : null,
    reset: reset
  };
}

function jsonResponse_(value) {
  return ContentService.createTextOutput(JSON.stringify(value)).setMimeType(ContentService.MimeType.JSON);
}

function doPost(e) {
  try {
    var data = parseRequest_(e);
    if (data.eventType === "course_contact") {
      sendCourseContact_(data);
      return textResponse_("contact-ok");
    }
    if (data.eventType === "lesson_feedback") {
      recordLessonFeedback_(data);
      return textResponse_("feedback-ok");
    }
    if (data.eventType === "course_completed") {
      recordCompletion_(data);
      return textResponse_("completion-ok");
    }
    if (data.eventType === "review") {
      recordReview_(data);
      return textResponse_("review-ok");
    }

    recordEnrollment_(data);
    return textResponse_("ok");
  } catch (error) {
    console.error(error && error.stack ? error.stack : error);
    return textResponse_("error");
  }
}

function parseRequest_(e) {
  if (!e || !e.postData || !e.postData.contents) {
    throw new Error("Missing request body");
  }
  var data = JSON.parse(e.postData.contents);
  if (!data || typeof data !== "object") {
    throw new Error("Invalid request body");
  }
  return data;
}

function feedbackSheet_(book, create) {
  var sheet = book.getSheetByName(FEEDBACK_SHEET_NAME);
  if (!sheet && !create) return null;
  if (!sheet) sheet = book.insertSheet(FEEDBACK_SHEET_NAME, book.getSheets().length);
  if (sheet.getSheetId() === book.getSheets()[0].getSheetId()) {
    throw new Error("Keep the registration tab first.");
  }
  if (!sheet.getLastRow() && create) {
    sheet.appendRow(FEEDBACK_HEADERS);
    sheet.setFrozenRows(1);
    sheet.setColumnWidth(5, 440);
    sheet.getRange("E:E").setWrap(true);
  }
  if (sheet.getLastRow() && (sheet.getLastColumn() !== FEEDBACK_HEADERS.length ||
      JSON.stringify(sheet.getRange(1, 1, 1, FEEDBACK_HEADERS.length).getValues()[0]) !== JSON.stringify(FEEDBACK_HEADERS))) {
    throw new Error("Check the Lesson Feedback headers before saving.");
  }
  return sheet;
}

// The row is also the receipt. A reply lost after flush can be retried safely.
function recordLessonFeedback_(data) {
  var id = typeof data.reportId === "string" ? data.reportId : "";
  var client = typeof data.clientId === "string" ? data.clientId : "";
  var lessonId = typeof data.lessonId === "string" ? data.lessonId : "";
  var title = typeof data.lessonTitle === "string" ? data.lessonTitle.trim() : "";
  var message = typeof data.message === "string" ? data.message.trim() : "";
  if (!/^[a-zA-Z0-9-]{16,80}$/.test(id) || !/^[a-zA-Z0-9-]{16,80}$/.test(client) ||
      !/^[a-z0-9_-]{1,80}$/.test(lessonId) || !title || title.length > 100 || /[\r\n\x00-\x1f]/.test(title) ||
      !message || message.length > 2500 || data.website) throw new Error("Invalid lesson feedback");
  var hash = Utilities.base64EncodeWebSafe(Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, JSON.stringify([lessonId, title, message])));
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    // Honor receipts for messages already emailed just before the rollout.
    var legacy = PropertiesService.getScriptProperties().getProperty("lesson-feedback-sent:" + id);
    if (legacy) {
      if (JSON.parse(legacy).hash !== hash) throw new Error("Feedback request changed");
      return;
    }
    // A digest may start with a minus sign. A stable prefix keeps it literal.
    var receipt = "sha256-" + hash;
    var sheet = feedbackSheet_(SpreadsheetApp.getActiveSpreadsheet(), true);
    var count = sheet.getLastRow() - 1;
    var found = count && sheet.getRange(2, 2, count, 1).createTextFinder(id)
      .matchEntireCell(true).matchCase(true).findNext();
    if (found) {
      if (sheet.getRange(found.getRow(), 6).getValue() !== receipt) throw new Error("Feedback request changed");
      return;
    }
    var now = Date.now();
    var cache = CacheService.getScriptCache();
    var rateKey = "lesson-feedback-client:" + client;
    var rate = JSON.parse(cache.get(rateKey) || "{}");
    if (!rate.until || rate.until <= now) rate = { until: now + 3600000, count: 0 };
    if (rate.count >= 5) throw new Error("Feedback sending limit reached");
    sheet.appendRow([new Date(now), sheetText_(id), sheetText_(lessonId), sheetText_(title),
      sheetText_(message), receipt]);
    SpreadsheetApp.flush();
    rate.count++;
    cache.put(rateKey, JSON.stringify(rate), Math.max(1, Math.ceil((rate.until - now) / 1000)));
  } finally { lock.releaseLock(); }
}

// Contact messages go only to the course inbox, with the visitor as Reply-To.
function sendCourseContact_(data) {
  var id = typeof data.reportId === "string" ? data.reportId : "";
  var client = typeof data.clientId === "string" ? data.clientId : "";
  var name = typeof data.name === "string" ? data.name.trim() : "";
  var email = typeof data.email === "string" ? data.email.trim() : "";
  var message = typeof data.message === "string" ? data.message.trim() : "";
  if (!/^[a-zA-Z0-9-]{16,80}$/.test(id) || !/^[a-zA-Z0-9-]{16,80}$/.test(client) ||
      name.length > 100 || /[\x00-\x1f\x7f]/.test(name) ||
      email.length > 254 || !/^[a-zA-Z0-9.!#$%&'*+\/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]*[a-zA-Z0-9])?)+$/.test(email) ||
      !message || message.length > 5000 || data.website) throw new Error("Invalid contact message");
  var hash = Utilities.base64EncodeWebSafe(Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, JSON.stringify([name, email, message])));
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var properties = PropertiesService.getScriptProperties();
    var now = Date.now(), prefix = "course-contact-sent:";
    var receipt = properties.getProperty(prefix + id);
    if (receipt) {
      if (JSON.parse(receipt).hash !== hash) throw new Error("Contact request changed");
      return;
    }
    var day = new Date(now).toISOString().slice(0,10);
    var budget = JSON.parse(properties.getProperty("course-contact-budget") || "{}");
    if (budget.day !== day) budget = { day: day, count: 0 };
    var cache = CacheService.getScriptCache();
    var rateKey = "course-contact-client:" + client;
    var rate = JSON.parse(cache.get(rateKey) || "{}");
    if (!rate.until || rate.until <= now) rate = { until: now + 3600000, count: 0 };
    if (budget.count >= 20 || rate.count >= 3 || MailApp.getRemainingDailyQuota() <= 10) throw new Error("Contact sending limit reached");
    MailApp.sendEmail({
      to: NOTIFICATION_EMAIL, replyTo: email, subject: "Course contact" + (name ? ": " + name : ""),
      body: "Name: " + (name || "Not provided") + "\nEmail: " + email + "\nMessage ID: " + id + "\n\n" + message
    });
    properties.setProperty(prefix + id, JSON.stringify({ at: now, hash: hash }));
    budget.count++; properties.setProperty("course-contact-budget", JSON.stringify(budget));
    rate.count++; cache.put(rateKey, JSON.stringify(rate), Math.max(1, Math.ceil((rate.until - now) / 1000)));
    var all = properties.getProperties();
    Object.keys(all).forEach(function(key) {
      if (key.indexOf(prefix) === 0 && JSON.parse(all[key]).at < now - 86400000) properties.deleteProperty(key);
    });
  } finally { lock.releaseLock(); }
}

function recordEnrollment_(data) {
  var country = clean_(data.country);
  if (country && COURSE_COUNTRIES.indexOf(country) === -1) throw new Error("Invalid country selection");
  // The new form requires a country. Older pages and queued signups can still
  // send the legacy payload, preserving returning-student and retry behavior.
  if (data.registrationVersion === 2 && (!clean_(data.firstName) || !country)) {
    throw new Error("First name and country are required");
  }
  var firstName = clean_(data.firstName) || "Student";
  var studentId = clean_(data.studentId);
  if (!studentId) throw new Error("Missing student ID");

  // Check and append under the same lock. A retry acknowledges the original
  // registration without changing its details.
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var enrollment = getEnrollmentSheet_(studentId);
    if (!enrollment) return;
    var values = new Array(enrollment.width).fill("");
    values[0] = new Date();
    values[1] = sheetText_(firstName);
    values[enrollment.studentIdColumn - 1] = sheetText_(studentId);
    values[enrollment.countryColumn - 1] = country;
    enrollment.sheet.appendRow(values);
    SpreadsheetApp.flush();
  } finally {
    lock.releaseLock();
  }
}

function enrollmentLayout_(sheet) {
  var width = sheet.getLastColumn();
  var headers = sheet.getRange(1, 1, 1, Math.max(1, width)).getValues()[0];
  var normalized = headers.map(function(header) { return clean_(header).toLowerCase(); });
  if (["timestamp", "registered at", "date"].indexOf(normalized[0]) === -1 || normalized[1] !== "first name") {
    throw new Error("The first enrollment columns must be Timestamp and First Name");
  }
  var studentIndexes = [], countryIndexes = [], retiredColumns = [];
  normalized.forEach(function(header, index) {
    if (header === "student id" || header === "certificate?") studentIndexes.push(index);
    if (header === "country") countryIndexes.push(index);
    if (["last name", "email", "city", "state"].indexOf(header) !== -1) retiredColumns.push(index + 1);
  });
  // Older setup instructions sometimes left G1 blank, but G already held IDs.
  var legacyBlankId = !studentIndexes.length && normalized.slice(2, 6).join("|") === "last name|email|city|state" && !normalized[6];
  if (legacyBlankId) studentIndexes.push(6);
  if (studentIndexes.length !== 1 || studentIndexes[0] < 2 || countryIndexes.length > 1 || (countryIndexes.length && countryIndexes[0] < 2)) {
    throw new Error("Enrollment requires one Student ID column and at most one separate Country column");
  }
  return { sheet: sheet, headers: headers, width: Math.max(width, studentIndexes[0] + 1),
    studentIdColumn: studentIndexes[0] + 1, countryColumn: countryIndexes.length ? countryIndexes[0] + 1 : null,
    retiredColumns: retiredColumns };
}

function findEnrollment_(layout, studentId) {
  var count = layout.sheet.getLastRow() - 1;
  if (count < 1) return null;
  return layout.sheet.getRange(2, layout.studentIdColumn, count, 1)
    .createTextFinder(studentId).matchEntireCell(true).matchCase(true).findNext();
}

function getEnrollmentSheet_(studentId) {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  if (!sheet.getLastRow()) sheet.appendRow(["Timestamp", "First Name", "Student ID", "Country"]);
  var layout = enrollmentLayout_(sheet);
  if (studentId && findEnrollment_(layout, studentId)) return null;
  if (clean_(layout.headers[layout.studentIdColumn - 1]) !== "Student ID") {
    sheet.getRange(1, layout.studentIdColumn).setValues([["Student ID"]]);
  }
  if (!layout.countryColumn) {
    layout.countryColumn = ++layout.width;
    while (layout.width > sheet.getMaxColumns()) sheet.insertColumnAfter(sheet.getMaxColumns());
    sheet.getRange(1, layout.countryColumn).setValues([["Country"]]);
  }
  return layout;
}

// Historical migration only. Do not run for the privacy update.
// It is not called by doGet/doPost. A full backup is created before removing columns.
function migrateEnrollmentSheet() {
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var spreadsheet = SpreadsheetApp.getActiveSpreadsheet();
    var sheet = spreadsheet.getSheets()[0];
    if (!sheet.getLastRow()) {
      getEnrollmentSheet_();
      return "Created the four-column enrollment sheet.";
    }
    var layout = enrollmentLayout_(sheet); // Validate before making any changes.
    var backupName = "";
    if (layout.retiredColumns.length) {
      backupName = "Enrollment backup " + new Date().getTime();
      sheet.copyTo(spreadsheet).setName(backupName);
    }
    getEnrollmentSheet_(); // Normalize the ID heading and add Country if missing.
    layout.retiredColumns.sort(function(a, b) { return b - a; }).forEach(function(column) {
      sheet.deleteColumns(column, 1);
    });
    sheet.getRange(1, 1).setValues([["Timestamp"]]);
    SpreadsheetApp.flush();
    var message = backupName ? "Enrollment cleaned up. Historical data is preserved in " + backupName + "." : "Enrollment is already clean. No columns removed.";
    console.log(message);
    return message;
  } finally {
    lock.releaseLock();
  }
}

// Older tabs send the certificate name in both name fields. For those tabs
// use the enrollment nickname, never the certificate text.
function enrollmentNickname_(studentId) {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  if (sheet.getLastRow() < 2) return "Student";
  var match = findEnrollment_(enrollmentLayout_(sheet), studentId);
  return match ? clean_(sheet.getRange(match.getRow(), 2).getValues()[0][0]) || "Student" : "Student";
}

function recordCompletion_(data) {
  var completionId = clean_(data.completionId);
  var studentId = clean_(data.studentId);
  if (!completionId || !studentId) throw new Error("Missing completion or student ID");
  var country = clean_(data.country);
  if (country && COURSE_COUNTRIES.indexOf(country) === -1) throw new Error("Invalid country selection");
  var score = normalizeScore_(data.score);
  if (score < 80) throw new Error("A passing completion score is required");

  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var layout = getCompletionSheet_();
    var sheet = layout.sheet;
    // Retries and edits to a locally printed certificate never change an existing row.
    if (findCompletionRow_(layout, completionId)) return;
    var firstName = data.completionPayloadVersion === 3 ? clean_(data.firstName) : enrollmentNickname_(studentId);
    if (!firstName) throw new Error("Missing registration name");
    // Only old layouts lack Country. Append the header at the far right so
    // historical cells, including scores and IDs, stay in their original columns.
    if (!layout.countryColumn) {
      if (layout.width === sheet.getMaxColumns()) sheet.insertColumnAfter(layout.width);
      sheet.getRange(1, layout.width + 1).setValues([["Country"]]);
      layout = completionLayout_(sheet);
    }
    var completedAt = new Date();
    var values = new Array(layout.width).fill("");
    values[0] = completedAt;
    values[1] = sheetText_(studentId);
    values[2] = sheetText_(firstName);
    values[layout.countryColumn - 1] = country;
    values[layout.scoreColumn - 1] = score;
    values[layout.completionIdColumn - 1] = sheetText_(completionId);
    values[layout.courseVersionColumn - 1] = sheetText_(data.courseVersion);
    sheet.appendRow(values);
    SpreadsheetApp.flush();
  } finally {
    lock.releaseLock();
  }
}

function completionLayout_(sheet) {
  var width = sheet.getLastColumn();
  var headers = sheet.getRange(1, 1, 1, Math.max(1, width)).getValues()[0].map(clean_);
  var target = ["Completed At", "Student ID", "First Name", "Last Name", "Country", "Final Score", "Completion ID", "Course Version"];
  var legacy = ["Completed At", "Student ID", "First Name", "Last Name", "City", "State", "Final Score", "Completion ID", "Course Version"];
  var transitional = ["Completed At", "Student ID", "First Name", "Last Name", "City", "State", "Country", "Final Score", "Completion ID", "Course Version"];
  var oldWithoutLastName = ["Completed At", "Student ID", "First Name", "City", "State", "Final Score", "Completion ID", "Course Version"];
  var signature = JSON.stringify(headers);
  var kind = signature === JSON.stringify(target) ? "target" :
    signature === JSON.stringify(legacy) ? "legacy" :
    signature === JSON.stringify(transitional) ? "transitional" :
    signature === JSON.stringify(oldWithoutLastName) ? "without-last-name" :
    signature === JSON.stringify(legacy.concat("Country")) || signature === JSON.stringify(oldWithoutLastName.concat("Country")) ? "extended" : "";
  if (!kind) {
    throw new Error("Course Completions headers do not match a supported layout. Restore the sheet from backup before retrying.");
  }
  return {
    sheet: sheet, kind: kind, headers: headers, width: width,
    countryColumn: headers.indexOf("Country") + 1,
    scoreColumn: headers.indexOf("Final Score") + 1,
    completionIdColumn: headers.indexOf("Completion ID") + 1,
    courseVersionColumn: headers.indexOf("Course Version") + 1
  };
}

function getCompletionSheet_() {
  var spreadsheet = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = spreadsheet.getSheetByName(COMPLETIONS_SHEET_NAME) || spreadsheet.insertSheet(COMPLETIONS_SHEET_NAME);
  if (!sheet.getLastRow()) {
    sheet.appendRow(["Completed At", "Student ID", "First Name", "Last Name", "Country", "Final Score", "Completion ID", "Course Version"]);
    sheet.setFrozenRows(1);
  }
  return completionLayout_(sheet);
}

function findCompletionRow_(layout, completionId) {
  var sheet = layout.sheet;
  var lastRow = sheet.getLastRow();
  if (lastRow < 2) return null;
  var match = sheet
    .getRange(2, layout.completionIdColumn, lastRow - 1, 1)
    .createTextFinder(completionId)
    .matchEntireCell(true)
    .findNext();
  return match ? match.getRow() : null;
}

// Historical migration only. Do not run for the privacy update. This function
// creates a full backup before deleting City and State, then leaves the active tab
// in the compact layout used for all future completion records.
function migrateCompletionSheet() {
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var spreadsheet = SpreadsheetApp.getActiveSpreadsheet();
    var sheet = spreadsheet.getSheetByName(COMPLETIONS_SHEET_NAME);
    if (!sheet) {
      getCompletionSheet_();
      return "Created the compact Course Completions sheet.";
    }
    if (!sheet.getLastRow()) {
      getCompletionSheet_();
      return "Initialized the empty Course Completions sheet.";
    }
    var before = completionLayout_(sheet); // Validate before backup or deletion.
    if (before.kind === "target") return "Course Completions is already clean. No columns removed.";
    if (before.kind === "extended") return "Country already present at the end. No columns removed.";
    var backupName = "Course Completions backup " + new Date().getTime();
    sheet.copyTo(spreadsheet).setName(backupName); // Stop here if backup creation fails.
    var layout = before;
    if (layout.kind === "without-last-name") {
      sheet.insertColumnAfter(3);
      sheet.getRange(1, 4).setValues([["Last Name"]]);
      layout = completionLayout_(sheet);
    }
    if (layout.kind === "legacy") {
      sheet.insertColumnAfter(6);
      sheet.getRange(1, 7).setValues([["Country"]]);
      layout = completionLayout_(sheet);
    }
    if (layout.kind !== "transitional") throw new Error("Course Completions could not be prepared for migration");
    // Delete right-to-left so the original City and State positions remain stable.
    sheet.deleteColumns(6, 1);
    sheet.deleteColumns(5, 1);
    SpreadsheetApp.flush();
    var finalLayout = completionLayout_(sheet);
    if (finalLayout.kind !== "target") throw new Error("Course Completions migration did not produce the expected layout");
    var message = "Course Completions cleaned up. Historical data is preserved in " + backupName + ".";
    console.log(message);
    return message;
  } finally {
    lock.releaseLock();
  }
}

function recordReview_(data) {
  var reviewId = clean_(data.reviewId);
  var studentId = clean_(data.studentId);
  if (!reviewId || !studentId) throw new Error("Review ID and student ID are required");

  var usefulness = normalizeRating_(data.usefulnessRating);
  var testimonial = sheetSafe_(data.testimonial, 2500);
  // Publication permission applies only to the written review, never improvement feedback.
  var quotePermission = testimonial ? (clean_(data.quotePermission) || "none") : "none";
  if (["none", "anonymous", "first_name"].indexOf(quotePermission) === -1) {
    throw new Error("Invalid quote permission");
  }
  // The old client inferred permission from a nonempty review. Require the
  // new, explicit checkbox on every write. Historical feed rows are untouched.
  if (data.publishReview !== true) quotePermission = "none";
  var quoteFirstName = quotePermission === "first_name" ? sheetSafe_(data.quoteFirstName, 80) : "";
  if (quotePermission === "first_name" && !quoteFirstName) {
    throw new Error("A first name is required for first-name quote permission");
  }

  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var sheet = getReviewSheet_();
    // Support the old layout until G–J are deleted, then write feedback into G–J.
    var feedbackColumn = sheet.getRange(1, 7).getValues()[0][0] === "Improvement" ? 7 : 11;
    var now = new Date();
    var existingRow = findReviewRow_(sheet, reviewId);
    var reviewValues = [
      now,
      sheetText_(reviewId),
      sheetText_(studentId),
      sheetText_(data.courseVersion),
      usefulness
    ];
    var feedbackValues = [
      sheetSafe_(data.improvement, 2500),
      testimonial,
      quotePermission,
      quoteFirstName
    ];

    if (existingRow) {
      // Preserve Submitted At (A). Review ID continues to identify the same row.
      var retiredValues = feedbackColumn === 11 ? sheet.getRange(existingRow, 7, 1, 4).getValues()[0] : [];
      var updatedValues = reviewValues.concat(retiredValues, feedbackValues);
      // Keep rating, text, publication permission, and name in the same range write.
      sheet.getRange(existingRow, 2, 1, updatedValues.length).setValues([updatedValues]);
    } else {
      var retiredColumns = feedbackColumn === 11 ? ["", "", "", ""] : [];
      sheet.appendRow([now].concat(reviewValues, retiredColumns, feedbackValues));
    }
    SpreadsheetApp.flush();
  } finally {
    lock.releaseLock();
  }
}

function getReviewSheet_() {
  var spreadsheet = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = spreadsheet.getSheetByName(REVIEWS_SHEET_NAME);
  var headers = [
    "Submitted At",
    "Updated At",
    "Review ID",
    "Student ID",
    "Course Version",
    "Usefulness Rating",
    "Improvement",
    "Testimonial",
    "Quote Permission",
    "Quote First Name"
  ];
  if (!sheet) {
    sheet = spreadsheet.insertSheet(REVIEWS_SHEET_NAME);
    sheet.appendRow(headers);
    sheet.setFrozenRows(1);
  } else {
    // Validate before writing so partial deletions or reordered columns cannot misfile answers.
    var currentHeaders = sheet.getRange(1, 1, 1, Math.max(1, sheet.getLastColumn())).getValues()[0];
    var legacyHeaders = headers.slice(0, 6).concat(
      ["Confidence Before", "Confidence After", "Most Useful", "What Changed"], headers.slice(6));
    if (JSON.stringify(currentHeaders) !== JSON.stringify(headers) &&
        JSON.stringify(currentHeaders) !== JSON.stringify(legacyHeaders)) {
      throw new Error("Reviews headers do not match the supported layout. Delete the four retired columns together, leaving Submitted At through Usefulness Rating followed by Improvement, Testimonial, Quote Permission, and Quote First Name.");
    }
  }
  return sheet;
}

function findReviewRow_(sheet, reviewId) {
  var lastRow = sheet.getLastRow();
  if (lastRow < 2) return null;
  var match = sheet
    .getRange(2, 3, lastRow - 1, 1)
    .createTextFinder(reviewId)
    .matchEntireCell(true)
    .findNext();
  return match ? match.getRow() : null;
}

function normalizeRating_(value) {
  var rating = Number(value);
  if (!isFinite(rating) || rating < 1 || rating > 5 || Math.round(rating) !== rating) {
    throw new Error("Review ratings must be whole numbers from 1 to 5");
  }
  return rating;
}

function sheetText_(value) {
  var text = clean_(value);
  return /^[=+\-@]/.test(text) ? "'" + text : text;
}
function sheetSafe_(value, maxLength) {
  return sheetText_(clean_(value).slice(0, maxLength || 2500));
}

function normalizeScore_(value) {
  var score = Number(value);
  if (!isFinite(score)) throw new Error("A valid completion score is required");
  return Math.max(0, Math.min(100, Math.round(score)));
}

function clean_(value) {
  return value == null ? "" : String(value).trim();
}

function textResponse_(value) {
  return ContentService.createTextOutput(value)
    .setMimeType(ContentService.MimeType.TEXT);
}

// Run once as the course owner in the spreadsheet-bound editor. This function
// never sends mail and never calls either of the historical migrations.
function installDailyCourseReport() {
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var book = SpreadsheetApp.getActiveSpreadsheet();
    var first = book.getSheets()[0];
    if (first.getLastRow()) enrollmentLayout_(first);
    feedbackSheet_(book, true);
    SpreadsheetApp.flush();
    var installed = ScriptApp.getProjectTriggers().some(function(trigger) {
      return trigger.getHandlerFunction() === "sendDailyCourseReport" &&
        trigger.getEventType() === ScriptApp.EventType.CLOCK;
    });
    if (!installed) {
      ScriptApp.newTrigger("sendDailyCourseReport").timeBased()
        .atHour(8).nearMinute(0).everyDays(1).inTimezone(REPORT_ZONE).create();
    }
    console.log("Daily course report scheduled around 8 a.m. Central.");
  } finally { lock.releaseLock(); }
}

// Establish both Central midnights independently, including 23- and 25-hour days.
function reportPeriod_(now) {
  var today = Utilities.formatDate(now, REPORT_ZONE, "yyyy-MM-dd");
  var end = Utilities.parseDate(today, REPORT_ZONE, "yyyy-MM-dd");
  var yesterday = Utilities.formatDate(new Date(end.getTime() - 12 * 3600000), REPORT_ZONE, "yyyy-MM-dd");
  return { day: yesterday, start: Utilities.parseDate(yesterday, REPORT_ZONE, "yyyy-MM-dd"), end: end };
}

// Read only the columns needed for aggregation. Historical duplicate IDs count
// once on their earliest date even if a tab has been sorted in reverse order.
function reportRows_(sheet, idColumn, valueColumn, period, visit) {
  var count = sheet.getLastRow() - 1;
  if (count < 1) return;
  function column(number) { return sheet.getRange(2, number, count, 1).getValues(); }
  var dates = column(1), ids = column(idColumn), values = valueColumn ? column(valueColumn) : null;
  var earliest = new Map();
  dates.forEach(function(row, index) {
    var id = clean_(ids[index][0]);
    var date = row[0];
    if (!id || !date) return;
    if (typeof date === "string" && /^\d{4}-\d{2}-\d{2}$/.test(date)) {
      date = Utilities.parseDate(date, REPORT_ZONE, "yyyy-MM-dd");
    } else if (!(date instanceof Date)) {
      date = new Date(date);
    }
    if (!isFinite(date.getTime()) || date >= period.end) return;
    if (!earliest.has(id) || date < earliest.get(id).date) {
      earliest.set(id, { date: date, value: values && values[index][0] });
    }
  });
  earliest.forEach(function(record) { visit(record.date >= period.start, record.value); });
}

function courseReport_(book, period) {
  function totals() {
    return { registrations: 0, countries: new Map(), completions: 0, scores: 0, scoreSum: 0,
      reviews: 0, ratingSum: 0, feedback: 0 };
  }
  var yesterday = totals(), all = totals();
  function count(sheet, idColumn, valueColumn, add) {
    reportRows_(sheet, idColumn, valueColumn, period, function(recent, value) {
      add(all, value);
      if (recent) add(yesterday, value);
    });
  }
  var enrollments = book.getSheets()[0];
  if (enrollments.getLastRow() > 1) {
    var layout = enrollmentLayout_(enrollments);
    count(enrollments, layout.studentIdColumn, layout.countryColumn, function(stats, country) {
      stats.registrations++;
      if (COURSE_COUNTRIES.indexOf(country) >= 0) {
        stats.countries.set(country, (stats.countries.get(country) || 0) + 1);
      }
    });
  }
  var completions = book.getSheetByName(COMPLETIONS_SHEET_NAME);
  if (completions && completions.getLastRow() > 1) {
    var columns = completionLayout_(completions);
    count(completions, columns.completionIdColumn, columns.scoreColumn, function(stats, score) {
      stats.completions++;
      if (Number(score) >= 80 && Number(score) <= 100) {
        stats.scores++;
        stats.scoreSum += Number(score);
      }
    });
  }
  var reviews = book.getSheetByName(REVIEWS_SHEET_NAME);
  if (reviews && reviews.getLastRow() > 1) {
    var headers = reviews.getRange(1, 1, 1, 6).getValues()[0];
    if (headers[0] !== "Submitted At" || headers[2] !== "Review ID" || headers[5] !== "Usefulness Rating") {
      throw new Error("Check the Reviews headers.");
    }
    count(reviews, 3, 6, function(stats, value) {
      var stars = Number(value);
      if (!Number.isInteger(stars) || stars < 1 || stars > 5) return;
      stats.reviews++;
      stats.ratingSum += stars;
    });
  }
  var feedback = feedbackSheet_(book, false);
  if (feedback) count(feedback, 2, null, function(stats) { stats.feedback++; });

  function section(heading, stats) {
    var top = Array.from(stats.countries).sort(function(a, b) {
      return b[1] - a[1] || a[0].localeCompare(b[0]);
    }).slice(0, 5).map(function(entry) { return entry[0] + " (" + entry[1] + ")"; });
    return [
      heading,
      "Registrations  " + stats.registrations,
      "Course completions  " + stats.completions,
      "Average passing score  " + (stats.scores ? (stats.scoreSum / stats.scores).toFixed(1) + "%" : "—"),
      "Countries represented  " + stats.countries.size,
      "Top countries  " + (top.join(", ") || "—"),
      "Course reviews  " + stats.reviews,
      "Average rating  " + (stats.reviews ? (stats.ratingSum / stats.reviews).toFixed(2) + " / 5" : "—"),
      "Lesson feedback messages  " + stats.feedback
    ].join("\n");
  }
  var url = book.getUrl().split("#")[0];
  return [
    section("Yesterday · " + period.day + " (Central time)", yesterday),
    section("All time through " + period.day, all),
    "Open Course Users\n" + url,
    feedback ? "Read private lesson feedback\n" + url + "#gid=" + feedback.getSheetId() : "",
    "Registrations count distinct student IDs. One person can use multiple browsers. " +
      "Countries come from registrations. Completions count recorded certificates. " +
      "Reviews use their original submission dates and current ratings."
  ].filter(Boolean).join("\n\n");
}

// Only the owner's clock trigger and manual editor runs call this function.
// A user lock protects against overlapping runs without blocking student writes.
function sendDailyCourseReport() {
  var lock = LockService.getUserLock();
  lock.waitLock(10000);
  try {
    var period = reportPeriod_(new Date());
    var properties = PropertiesService.getScriptProperties();
    var key = "course-report-last-sent";
    if (properties.getProperty(key) === period.day) return;
    var body = courseReport_(SpreadsheetApp.getActiveSpreadsheet(), period);
    MailApp.sendEmail(NOTIFICATION_EMAIL, "Nate & Luke’s AI Course — Daily Report · " + period.day, body);
    properties.setProperty(key, period.day);
  } finally { lock.releaseLock(); }
}
