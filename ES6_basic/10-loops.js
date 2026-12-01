export default function appendToEachArrayValue(array, appendString) {
  const result = array;
  for (const [index, value] of result.entries()) {
    result[index] = appendString + value;
  }
  return result;
}
