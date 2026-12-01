import readDatabase from '../utils';

export default class StudentsController {
  static async getAllStudents(request, response) {
    try {
      const fields = await readDatabase(process.argv[2]);
      const lines = ['This is the list of our students'];
      const sortedFields = Object.keys(fields)
        .sort((a, b) => a.toLowerCase().localeCompare(b.toLowerCase()));
      for (const field of sortedFields) {
        const names = fields[field];
        lines.push(`Number of students in ${field}: ${names.length}. List: ${names.join(', ')}`);
      }
      return response.status(200).send(lines.join('\n'));
    } catch (error) {
      return response.status(500).send('Cannot load the database');
    }
  }

  static async getAllStudentsByMajor(request, response) {
    const { major } = request.params;
    if (major !== 'CS' && major !== 'SWE') {
      return response.status(500).send('Major parameter must be CS or SWE');
    }
    try {
      const fields = await readDatabase(process.argv[2]);
      return response.status(200).send(`List: ${(fields[major] || []).join(', ')}`);
    } catch (error) {
      return response.status(500).send('Cannot load the database');
    }
  }
}
