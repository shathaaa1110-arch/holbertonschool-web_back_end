const readline = require('readline');

console.log('Welcome to Holberton School, what is your name?');
const input = readline.createInterface({ input: process.stdin });
input.on('line', (name) => {
  console.log(`Your name is: ${name}`);
});
input.on('close', () => {
  console.log('This important software is now closing');
});
