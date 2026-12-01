const fs = require('fs');

function countStudents(path) {
  let content;
  try {
    content = fs.readFileSync(path, 'utf8');
  } catch (error) {
    throw new Error('Cannot load the database');
  }
  const lines = content.split(/\r?\n/).filter((line) => line.trim() !== '');
  const students = lines.slice(1).map((line) => line.split(','));
  const fields = {};
  for (const row of students) {
    const firstName = row[0].trim();
    const field = row[row.length - 1].trim();
    if (!fields[field]) fields[field] = [];
    fields[field].push(firstName);
  }
  const report = [`Number of students: ${students.length}`];
  for (const [field, names] of Object.entries(fields)) {
    report.push(`Number of students in ${field}: ${names.length}. List: ${names.join(', ')}`);
  }
  report.forEach((line) => console.log(line));
}

module.exports = countStudents;
