# Number to Word Converter

A Python-based utility that converts numeric values into their word representations.

## Features

- Converts numbers from 0 to 9999 into words
- Handles special cases for teens (11-19)
- Supports place values (ones, tens, hundreds, thousands)
- Input validation and error handling
- Clean and readable output format

## Usage

The project contains a Jupyter Notebook (`src/test.ipynb`) that demonstrates the number-to-word conversion functionality.

### Number Ranges

- Single digits (0-9): "zero" to "nine"
- Teens (10-19): "ten" to "nineteen"
- Two digits (20-99): "twenty" to "ninety-nine"
- Three digits (100-999): "one hundred" to "nine hundred ninety-nine"
- Four digits (1000-9999): "one thousand" to "nine thousand nine hundred ninety-nine"

### Example Usage

```python
Enter a number: 1234
The word for 1234 is: one thousand two hundred thirty four
```

## Project Structure

```
number_to_word/
├── src/
│   ├── test.ipynb      # Main implementation and testing notebook
├── READme.md           # Project documentation
```

## Lists Used

- `to_nine`: Basic numbers (0-9)
- `ten_to_twenty`: Special cases for 10-19
- `tens`: Multiples of 10 (20, 30, ..., 90)
- `bigs`: Place values (hundred, thousand)

## Error Handling

- Validates numeric input
- Checks for valid range (0-9999)
- Provides clear error messages for invalid inputs

## Future Improvements

- Support for larger numbers (millions, billions)
- Currency conversion support
- Ordinal number support (1st, 2nd, 3rd, etc.)
- Command-line interface
- Unit tests
- Support for different languages

## Contributing

Feel free to contribute to this project by:
1. Forking the repository
2. Creating a feature branch
3. Committing your changes
4. Opening a pull request

## License

This project is open source and available under the MIT License.
