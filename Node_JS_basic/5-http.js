const http = require('http');
const countStudents = require('./3-read_file_async');

const app = http.createServer((request, response) => {
  response.setHeader('Content-Type', 'text/plain');
  const pathname = request.url.split('?')[0];
  if (pathname === '/') {
    response.end('Hello Holberton School!');
  } else if (pathname === '/students') {
    const heading = 'This is the list of our students\n';
    countStudents(process.argv[2])
      .then((report) => response.end(heading + report))
      .catch(() => response.end(`${heading}Cannot load the database`));
  } else {
    response.statusCode = 404;
    response.end('Not found');
  }
});

app.listen(1245, '127.0.0.1');
module.exports = app;
