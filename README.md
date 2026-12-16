# freeCodeCamp Daily Coding Challenges

My Python solutions to [freeCodeCamp's Daily Coding Challenges](https://www.freecodecamp.org/learn/daily-coding-challenge/).

I use this repository to keep track of the challenges I've completed and document how I approached each problem.

## Repository Structure

<details>
<summary>View repository structure</summary>

```text
FreeCodeCamp-Daily-Challenges/
├── README.md
├── August-2025/
│   ├── August-11_VowelBalance.py
│   ├── August-12_BaseCheck.py
│   ├── August-13_FibonacciSequence.py
│   ├── August-14_SPACEJAM.py
│   ├── August-15_jbelmuText.py
│   ├── August-16_AnagramChecker.py
│   ├── August-17_TargetedSum.py
│   ├── August-18_Factorializer.py
│   ├── August-19_SumSquares.py
│   ├── August-20_3Strikes.py
│   ├── August-21_MilePace.py
│   ├── August-22_MessageDecoder.py
│   ├── August-23_UnaturalPrime.py
│   ├── August-24_CharacterBattle.py
│   ├── August-25_ReverseParenthesis.py
│   ├── August-26_CamelCase.py
│   ├── August-27_UnorderOfOperations.py
│   ├── August-28_SecondBest.py
│   ├── August-29_CandleLight.py
│   ├── August-30_ArrayDuplicates.py
│   └── August-31_HexGenerator.py
└── September-2025/
    ├── September-01_Tribonacci_Sequence.py
    ├── September-03_Pangram.py
    ├── September-04_VowelRepeater.py
    ├── September-09_AllUnique.py
    ├── September-10_ArrayDiff.py
    ├── September-11_ReverseSentence.py
    ├── September-13_MissingNumbers.py
    ├── September-14_WordFrequency.py
    ├── September-18_FillTank.py
    ├── September-22_Digits_vs_Letters.py
    ├── September-23_StringMirror.py
    ├── September-24_PerfectSquare.py
    ├── September-25_SecondLargest.py
    ├── September-26_CaughtSpeeding.py
    ├── September-27_SpamDetector.py
    ├── September-28_csvparser.py
    ├── September-29_Longest_word.py
    └── September-30_PhoneNumberFormater.py
```

</details>

## Table of Contents

- [About](#about)
- [Approach](#approach)
- [Progress](#progress)
- [Completed Challenges](#completed-challenges)
  - [August 11 – Vowel Balance](#august-11--vowel-balance)
  - [August 12 – Base Check](#august-12--base-check)
  - [August 13 – Fibonacci Sequence](#august-13--fibonacci-sequence)
  - [August 14 – SPACE JAM](#august-14--space-jam)
  - [August 15 – Jbelmud Text](#august-15--jbelmud-text)
  - [August 16 – Anagram Checker](#august-16--anagram-checker)
  - [August 17 – Targeted Sum](#august-17--targeted-sum)
  - [August 18 – Factorializer](#august-18--factorializer)
  - [August 19 – Sum of Squares](#august-19--sum-of-squares)
  - [August 20 – 3 Strikes](#august-20--3-strikes)
  - [August 21 – Mile Pace](#august-21--mile-pace)
  - [August 22 – Message Decoder](#august-22--message-decoder)
  - [August 23 – Unnatural Prime](#august-23--unnatural-prime)
  - [August 24 – Character Battle](#august-24--character-battle)
  - [August 25 – Reverse Parentheses](#august-25--reverse-parentheses)
  - [August 26 – Camel Case](#august-26--camel-case)
  - [August 27 – Order of Operations](#august-27--order-of-operations)
  - [August 28 – Second Best](#august-28--second-best)
  - [August 29 – Candlelight](#august-29--candlelight)
  - [August 30 – Array Duplicates](#august-30--array-duplicates)
  - [August 31 – Hex Generator](#august-31--hex-generator)
  - [September 1 – Tribonacci Sequence](#september-1--tribonacci-sequence)
  - [September 3 – Pangram](#september-3--pangram)
  - [September 4 – Vowel Repeater](#september-4--vowel-repeater)
  - [September 9 – Unique Characters](#september-9--unique-characters)
  - [September 10 – Array Diff](#september-10--array-diff)
  - [September 11 – Reverse Sentence](#september-11--reverse-sentence)
  - [September 13 – Missing Numbers](#september-13--missing-numbers)
  - [September 14 – Word Frequency](#september-14--word-frequency)
  - [September 18 – Fill the Tank](#september-18--fill-the-tank)
  - [September 22 – Digits vs Letters](#september-22--digits-vs-letters)
  - [September 23 – String Mirror](#september-23--string-mirror)
  - [September 24 – Perfect Square](#september-24--perfect-square)
  - [September 25 – 2nd Largest](#september-25--2nd-largest)
  - [September 26 – Caught Speeding](#september-26--caught-speeding)
  - [September 27 – Spam Detector](#september-27--spam-detector)
  - [September 28 – CSV Header Parser](#september-28--csv-header-parser)
  - [September 29 – Longest Word](#september-29--longest-word)
  - [September 30 – Phone Number Formatter](#september-30--phone-number-formatter)

## About

This repository contains my solutions to the daily Python coding challenges from freeCodeCamp.

The goal is to practise problem-solving, strengthen my Python fundamentals, and become more comfortable working with different programming concepts.

## Approach

I focus on understanding each problem before writing a solution. I also try to use approaches I understand and can explain rather than choosing a complicated solution just because it is shorter or more advanced.

Each challenge includes a brief explanation of the approach used and why I chose it.

## Progress

| Category | Details |
|---|---|
| Challenges completed | 39 |
| Challenge period | August–September 2025 |
| Language | Python |
| Status | In progress |

---

## Completed Challenges

<details>
<summary><b>Click to expand all completed challenges</b></summary>

<br>

### August 11 – Vowel Balance

**File:** [`August-11_VowelBalance.py`](August-2025/August-11_VowelBalance.py)

**Approach**

Convert the string to lowercase and divide it into two halves. Count the vowels in each half using dictionaries, then compare the totals. For strings with an odd number of characters, the middle character is excluded.

**Why I Chose This Approach**

Splitting the string makes it easier to compare both sides independently. Dictionaries provide a straightforward way to keep track of vowel counts.

### August 12 – Base Check

**File:** [`August-12_BaseCheck.py`](August-2025/August-12_BaseCheck.py)

**Approach**

Create collections containing digits and letters, then use the requested base to determine which characters are valid. Convert each character to uppercase before checking whether it belongs to the allowed characters for that base.

**Why I Chose This Approach**

Using a collection of valid characters makes validation simple and avoids separate conditions for every possible base.

### August 13 – Fibonacci Sequence

**File:** [`August-13_FibonacciSequence.py`](August-2025/August-13_FibonacciSequence.py)

**Approach**

Start with the initial Fibonacci numbers and repeatedly append the sum of the last two numbers until the required sequence length is reached. Handle cases where the requested length is zero or one separately.

**Why I Chose This Approach**

A list makes it easy to access the previous two numbers and build the sequence one value at a time.

### August 14 – SPACE JAM

**File:** [`August-14_SPACEJAM.py`](August-2025/August-14_SPACEJAM.py)

**Approach**

Remove spaces from the original string, convert the remaining characters to uppercase, and join them with two spaces between each character.

**Why I Chose This Approach**

Python's string methods make this transformation straightforward without manually constructing the result character by character.

### August 15 – Jbelmud Text

**File:** [`August-15_jbelmuText.py`](August-2025/August-15_jbelmuText.py)

**Approach**

Split the text into individual words. Keep the first and last characters of each word unchanged while sorting the characters in between. Reconstruct the words and join them back into a sentence.

**Why I Chose This Approach**

Working with individual words makes it easier to manipulate their middle characters without changing their outer characters.

### August 16 – Anagram Checker

**File:** [`August-16_AnagramChecker.py`](August-2025/August-16_AnagramChecker.py)

**Approach**

Remove spaces and convert both strings to lowercase. Sort the characters in each string and compare the resulting lists.

**Why I Chose This Approach**

Sorting places the same characters in the same order when two strings are anagrams, making comparison simple.

### August 17 – Targeted Sum

**File:** [`August-17_TargetedSum.py`](August-2025/August-17_TargetedSum.py)

**Approach**

Use a dictionary to store numbers already visited alongside their indexes. For each number, calculate the difference between the target and current number, and check whether that difference is already in the dictionary. If it is, return the two indexes.

**Why I Chose This Approach**

A dictionary allows previously encountered numbers to be looked up efficiently without repeatedly checking every possible pair.

### August 18 – Factorializer

**File:** [`August-18_Factorializer.py`](August-2025/August-18_Factorializer.py)

**Approach**

Start with a result variable initialized to `1`. Loop through the required numbers and multiply each one into the running result.

**Why I Chose This Approach**

A simple loop makes the factorial calculation easy to follow and avoids unnecessary complexity.

### August 19 – Sum of Squares

**File:** [`August-19_SumSquares.py`](August-2025/August-19_SumSquares.py)

**Approach**

Create a list containing the square of each number. Then loop through that list and add the values together.

**Why I Chose This Approach**

Separating the squaring and addition steps makes the process easier to understand and follow.

### August 20 – 3 Strikes

**File:** [`August-20_3Strikes.py`](August-2025/August-20_3Strikes.py)

**Approach**

Loop through the required range of numbers, square each number, and convert the result to a string. Check whether the resulting string contains the character `3`.

**Why I Chose This Approach**

Converting the squared number to a string allows checking for a particular digit using a simple membership test.

### August 21 – Mile Pace

**File:** [`August-21_MilePace.py`](August-2025/August-21_MilePace.py)

**Approach**

Separate the minutes and seconds, convert the pace into total seconds, and divide by the number of miles. Convert the result back into minutes and seconds, using zero-padding where necessary.

**Why I Chose This Approach**

Performing the calculation in seconds avoids complications when dividing minutes and seconds separately.

### August 22 – Message Decoder

**File:** [`August-22_MessageDecoder.py`](August-2025/August-22_MessageDecoder.py)

**Approach**

Loop through each character in the message. Use `ord()` and `chr()` to shift alphabetic characters by the required amount. Apply modulo 26 to keep the shifted character within the alphabet and preserve the original letter's case. Leave non-alphabetic characters unchanged.

**Why I Chose This Approach**

Working with character codes makes it possible to shift letters mathematically without creating a separate lookup table.

### August 23 – Unnatural Prime

**File:** [`August-23_UnaturalPrime.py`](August-2025/August-23_UnaturalPrime.py)

**Approach**

Convert negative numbers to their positive equivalents, then reject values smaller than 2. Loop through possible divisors and check whether the number can be divided evenly. If a divisor is found, the number is not prime.

**Why I Chose This Approach**

Checking divisibility is a direct way to determine whether a number has factors other than 1 and itself.

### August 24 – Character Battle

**File:** [`August-24_CharacterBattle.py`](August-2025/August-24_CharacterBattle.py)

**Approach**

Create a dictionary assigning strength values to lowercase letters, uppercase letters, and digits. Use `zip()` to compare characters at corresponding positions in both armies. Retrieve their strengths using dictionary lookups and count the wins. Finally, compare army sizes to determine whether either army retreats before checking the battle results.

**Why I Chose This Approach**

A dictionary keeps the character strength values organized, while `zip()` makes it easy to compare corresponding characters without manually managing indexes.

### August 25 – Reverse Parentheses

**File:** [`August-25_ReverseParenthesis.py`](August-2025/August-25_ReverseParenthesis.py)

**Approach**

Use a `while` loop to process the string until no opening parentheses remain. Use `rfind()` to locate the innermost opening parenthesis, find its matching closing parenthesis, and reverse the text between them using slicing (`[::-1]`). Rebuild the string without those parentheses and repeat.

**Why I Chose This Approach**

Processing the innermost parentheses first makes nested parentheses easier to handle. String slicing also provides a simple way to reverse the selected section.

### August 26 – Camel Case

**File:** [`August-26_CamelCase.py`](August-2025/August-26_CamelCase.py)

**Approach**

Replace hyphens and underscores with spaces, then split the string into words. Convert the first word to lowercase and capitalize the first character of each remaining word. Join everything together without spaces.

**Why I Chose This Approach**

Breaking the string into words makes it easier to apply different capitalization rules to the first word and the remaining words.

### August 27 – Order of Operations

**File:** [`August-27_UnorderOfOperations.py`](August-2025/August-27_UnorderOfOperations.py)

**Approach**

Start with the first number as the running total. Process the remaining numbers from left to right, applying the operators in their given order. Use an index to cycle through the operators and reset it when necessary. Division uses floor division (`//`).

**Why I Chose This Approach**

A running total allows each operation to build on the previous result without needing separate calculations for every operator.

### August 28 – Second Best

**File:** [`August-28_SecondBest.py`](August-2025/August-28_SecondBest.py)

**Approach**

Remove duplicate laptop prices using `set()` and sort the remaining values. Find the second-highest distinct price. If it exceeds the budget, search for the highest affordable price instead. Return `0` if no suitable option exists.

**Why I Chose This Approach**

Using a set removes duplicate prices, while sorting makes it easier to identify the highest and second-highest values.

### August 29 – Candlelight

**File:** [`August-29_CandleLight.py`](August-2025/August-29_CandleLight.py)

**Approach**

Keep track of the total number of candles burned and the number of leftover candles. Inside a `while` loop, burn the available candles and add their leftovers to the running total. Use integer division (`//`) to calculate how many new candles can be made and modulo (`%`) to calculate remaining leftovers. Continue until there are no more candles to burn.

**Why I Chose This Approach**

A loop naturally represents the recycling process because each batch of new candles can be burned to produce more leftovers.

### August 30 – Array Duplicates

**File:** [`August-30_ArrayDuplicates.py`](August-2025/August-30_ArrayDuplicates.py)

**Approach**

Create a set of unique values from the original array. Loop through those values and use `count()` to identify which ones appear more than once. Sort the resulting list of duplicates before returning it.

**Why I Chose This Approach**

Using a set prevents checking the same value multiple times, while `count()` makes it easy to identify repeated elements.

### August 31 – Hex Generator

**File:** [`August-31_HexGenerator.py`](August-2025/August-31_HexGenerator.py)

**Approach**

Validate the requested dominant color (`red`, `green`, or `blue`). Generate a random value between 1 and 255 for the dominant channel, then generate two smaller values for the remaining channels. Arrange the values in RGB order according to the requested dominant color. Format each channel using `:02X` and combine them into a six-character hexadecimal color.

**Why I Chose This Approach**

Generating the RGB values separately makes it easier to control which color dominates. Python's hexadecimal formatting handles the conversion and ensures each channel occupies exactly two characters.

### September 1 – Tribonacci Sequence

**File:** [`September-01_Tribonacci_Sequence.py`](September-2025/September-01_Tribonacci_Sequence.py)

**Approach**

Copy the starting sequence so the original list isn't modified. Handle requested lengths of zero, one, or two directly. For longer sequences, use a `while` loop to add the next value by summing the last three values until the list reaches the requested length.

**Why I Chose This Approach**

Using a list keeps the sequence together and makes the last three values easy to access. The loop extends the sequence until it reaches the required length.

### September 3 – Pangram

**File:** [`September-03_Pangram.py`](September-2025/September-03_Pangram.py)

**Approach**

Convert both the sentence and the given letters to lowercase, then remove spaces and punctuation so only letters remain. Turn each string into a `set()` to remove repeated letters, sort the results, and compare the two sorted lists. If they match, the sentence uses every letter from the set and no others.

**Why I Chose This Approach**

Using sets removes duplicate letters, so only the letters themselves are compared and not how many times they appear. Sorting puts both collections in the same order, which makes the comparison simple.

### September 4 – Vowel Repeater

**File:** [`September-04_VowelRepeater.py`](September-2025/September-04_VowelRepeater.py)

**Approach**

Loop through each character in the string while keeping a running count of the vowels found so far. When a vowel appears, increase the count, add the vowel to the result, then add its lowercase form repeated one fewer time than the current count. Characters that aren't vowels are added to the result unchanged.

**Why I Chose This Approach**

A counter makes it easy to track how many times each vowel should be repeated. Multiplying a string by a number in Python is a simple way to build the repeated characters without an extra loop.

### September 9 – Unique Characters

**File:** [`September-09_AllUnique.py`](September-2025/September-09_AllUnique.py)

**Approach**

Loop through each character in the string and use `count()` to see how many times it appears. If any character appears more than once, return `False`. If the loop finishes without finding a repeat, return `True`.

**Why I Chose This Approach**

`count()` makes the check easy to read, and uppercase and lowercase letters are automatically treated as different characters, which is what the challenge asks for.

### September 10 – Array Diff

**File:** [`September-10_ArrayDiff.py`](September-2025/September-10_ArrayDiff.py)

**Approach**

Return an empty list straight away if both arrays contain the same values once sorted. Otherwise combine both arrays into one list, keep only the values that appear once in the combined list, and return them sorted alphabetically.

**Why I Chose This Approach**

Combining the arrays means a value found in both will appear more than once, so one `count()` check is enough to filter out the shared values.

### September 11 – Reverse Sentence

**File:** [`September-11_ReverseSentence.py`](September-2025/September-11_ReverseSentence.py)

**Approach**

Use `split()` with no arguments to break the sentence into words, which also ignores extra spaces. Add the words to a list, reverse the list with slicing (`[::-1]`), and join the words back together with a single space.

**Why I Chose This Approach**

`split()` already handles multiple spaces between words, and `join()` guarantees the result has exactly one space between each word.

### September 13 – Missing Numbers

**File:** [`September-13_MissingNumbers.py`](September-2025/September-13_MissingNumbers.py)

**Approach**

Turn the array into a set to remove duplicates, then find its smallest and largest values. Loop through every number in that range and add the ones that are not in the set to the result list.

**Why I Chose This Approach**

A set makes the membership check quick and removes duplicates automatically. Looping through the range produces the missing numbers already in ascending order.

### September 14 – Word Frequency

**File:** [`September-14_WordFrequency.py`](September-2025/September-14_WordFrequency.py)

**Approach**

Convert the paragraph to lowercase and split it into words. Strip commas, periods and exclamation marks from each word, then count how often each word appears using a dictionary. Sort the words by their counts from highest to lowest and return the first three.

**Why I Chose This Approach**

A dictionary is a natural way to keep a count for each word, and sorting by the stored counts makes it easy to pick the three most frequent.

### September 18 – Fill the Tank

**File:** [`September-18_FillTank.py`](September-2025/September-18_FillTank.py)

**Approach**

Calculate the cost of a full tank and the cost of the fuel already in the tank by multiplying each amount by the price per gallon. Subtract the two to get the cost of filling the rest, then format it as a dollar amount with two decimal places.

**Why I Chose This Approach**

Working out both costs separately keeps each step clear, and an f-string with `:.2f` handles the rounding and formatting in one go.

### September 22 – Digits vs Letters

**File:** [`September-22_Digits_vs_Letters.py`](September-2025/September-22_Digits_vs_Letters.py)

**Approach**

Use `filter()` with `str.isalpha` and `str.isdigit` to pull the letters and the digits out of the string. Compare how many of each there are and return `"letters"`, `"digits"` or `"tie"`.

**Why I Chose This Approach**

The built-in string methods already know what counts as a letter or a digit, so other characters are ignored without extra conditions.

### September 23 – String Mirror

**File:** [`September-23_StringMirror.py`](September-2025/September-23_StringMirror.py)

**Approach**

Remove every non-alphabetical character from both strings using `filter()` and `str.isalpha`. Reverse the first string with slicing and check whether it equals the second string.

**Why I Chose This Approach**

Cleaning both strings first means spaces and punctuation don't affect the result, and slicing makes the reversal a single step. Comparing case-sensitively keeps uppercase and lowercase letters distinct.

### September 24 – Perfect Square

**File:** [`September-24_PerfectSquare.py`](September-2025/September-24_PerfectSquare.py)

**Approach**

Return `True` straight away if the number is `0`. Otherwise loop through a list of integers, multiply each one by itself, and return `True` if the result matches the number. If none match, return `False`.

**Why I Chose This Approach**

Multiplying integers by themselves follows the definition of a perfect square directly, so the logic is easy to explain.

### September 25 – 2nd Largest

**File:** [`September-25_SecondLargest.py`](September-2025/September-25_SecondLargest.py)

**Approach**

Convert the array to a set and back to a list to remove duplicates, then find the largest value. Loop through the list again and keep track of the biggest number that is smaller than the largest one.

**Why I Chose This Approach**

Removing duplicates first makes sure the answer is the second largest distinct number, and a single loop avoids needing to sort the whole list.

### September 26 – Caught Speeding

**File:** [`September-26_CaughtSpeeding.py`](September-2025/September-26_CaughtSpeeding.py)

**Approach**

Collect every speed that is above the limit into a list. Add up how far over the limit each of those speeds is, then divide by the number of speeding vehicles to get the average. If nobody was speeding, return `[0, 0]`.

**Why I Chose This Approach**

Separating the speeding vehicles from the rest makes it simple to count them and to calculate the average amount over the limit.

### September 27 – Spam Detector

**File:** [`September-27_SpamDetector.py`](September-2025/September-27_SpamDetector.py)

**Approach**

Remove the formatting characters from the phone number and split it into the country code, area code and the two parts of the local number. Check each rule in turn: the country code, the area code range, whether the sum of the first three local digits appears in the last four, and whether any digit repeats four or more times in a row. Return `True` as soon as one rule matches, otherwise `False`.

**Why I Chose This Approach**

Breaking the number into its parts means each rule works on exactly the piece it needs. Returning early as soon as a rule matches keeps the logic easy to follow. For the repeated digits, checking whether a digit repeated four times appears in the number is a simple way to detect a run.

### September 28 – CSV Header Parser

**File:** [`September-28_csvparser.py`](September-2025/September-28_csvparser.py)

**Approach**

Split the line at each comma and use `strip()` on every heading to remove leading and trailing whitespace. A list comprehension builds the cleaned list in one line.

**Why I Chose This Approach**

Splitting on commas gives the headings directly, and a list comprehension is a short and readable way to clean each one.

### September 29 – Longest Word

**File:** [`September-29_Longest_word.py`](September-2025/September-29_Longest_word.py)

**Approach**

Remove the periods from the sentence and split it into words. Start with the first word as the longest, then loop through the rest and only replace it when a word is strictly longer.

**Why I Chose This Approach**

Only replacing the longest word when a longer one appears means that in a tie the first word is kept, as the challenge requires.

### September 30 – Phone Number Formatter

**File:** [`September-30_PhoneNumberFormater.py`](September-2025/September-30_PhoneNumberFormater.py)

**Approach**

Convert the number to a string and build the formatted result in parts using its digit positions: the country code with a `+`, the area code inside parentheses, and the local number with a hyphen. Join the parts together to get `+D (DDD) DDD-DDDD`.

**Why I Chose This Approach**

Building each section separately makes it clear which digits go where and keeps the format easy to check.

</details>

---

## License

This repository is primarily a personal learning archive of my solutions to freeCodeCamp's Daily Coding Challenges.
