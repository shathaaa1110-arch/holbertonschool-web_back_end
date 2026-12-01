import fs from 'fs';

export default function readDatabase(path) {
  return new Promise((resolve, reject) => {
    fs.readFile(path, 'utf8', (error, content) => {
      if (error) {
        reject(error);
        return;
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
      resolve(fields);
    });
  });
}
