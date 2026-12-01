const express = require('express');
const countStudents = require('./3-read_file_async');

const app = express();
app.get('/', (request, response) => {
  response.type('text').send('Hello Holberton School!');
});
app.get('/students', (request, response) => {
  const heading = 'This is the list of our students\n';
  countStudents(process.argv[2])
    .then((report) => response.type('text').send(heading + report))
    .catch(() => response.type('text').send(`${heading}Cannot load the database`));
});

app.listen(1245, '127.0.0.1');
module.exports = app;
