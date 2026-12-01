# NodeJS Basics

Console and standard-input exercises, synchronous and asynchronous CSV readers,
and HTTP/Express servers. The `full_server` directory separates database access,
controllers, and routes.

Run `npm install`, then `npm run dev` to serve the provided CSV on port 1245.
The full server supports `/`, `/students`, and `/students/CS` or `/students/SWE`.
An invalid major or unavailable database produces the specified HTTP 500 error.
The database argument is read at request time so the controllers remain testable.
