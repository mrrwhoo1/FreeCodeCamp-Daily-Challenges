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
    ├── September-08_AcronymBuilder.py
    ├── September-09_AllUnique.py
    ├── September-10_ArrayDiff.py
    ├── September-11_ReverseSentence.py
    ├── September-12_ScreenTime.py
    ├── September-13_MissingNumbers.py
    ├── September-14_WordFrequency.py
    ├── September-15_ThermostatAdjuster.py
    ├── September-16_SentenceCapitalizer.py
    ├── September-18_FillTank.py
    ├── September-19_PhotoStorage.py
    ├── September-20_FileStorage.py
    ├── September-21_VideoStorage.py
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
  - [August-2025](#august-2025)
  - [September-2025](#september-2025)
- [License](#license)

<details>
<summary><b>Jump to a completed challenge (46)</b></summary>

**August-2025**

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

**September-2025**

- [September 1 – Tribonacci Sequence](#september-1--tribonacci-sequence)
- [September 3 – Pangram](#september-3--pangram)
- [September 4 – Vowel Repeater](#september-4--vowel-repeater)
- [September 8 – Acronym Builder](#september-8--acronym-builder)
- [September 9 – Unique Characters](#september-9--unique-characters)
- [September 10 – Array Diff](#september-10--array-diff)
- [September 11 – Reverse Sentence](#september-11--reverse-sentence)
- [September 12 – Screen Time](#september-12--screen-time)
- [September 13 – Missing Numbers](#september-13--missing-numbers)
- [September 14 – Word Frequency](#september-14--word-frequency)
- [September 15 – Thermostat Adjuster](#september-15--thermostat-adjuster)
- [September 16 – Sentence Capitalizer](#september-16--sentence-capitalizer)
- [September 18 – Fill the Tank](#september-18--fill-the-tank)
- [September 19 – Photo Storage](#september-19--photo-storage)
- [September 20 – File Storage](#september-20--file-storage)
- [September 21 – Video Storage](#september-21--video-storage)
- [September 22 – Digits vs Letters](#september-22--digits-vs-letters)
- [September 23 – String Mirror](#september-23--string-mirror)
- [September 24 – Perfect Square](#september-24--perfect-square)
- [September 25 – 2nd Largest](#september-25--2nd-largest)
- [September 26 – Caught Speeding](#september-26--caught-speeding)
- [September 27 – Spam Detector](#september-27--spam-detector)
- [September 28 – CSV Header Parser](#september-28--csv-header-parser)
- [September 29 – Longest Word](#september-29--longest-word)
- [September 30 – Phone Number Formatter](#september-30--phone-number-formatter)

</details>

## About

This repository contains my solutions to the daily Python coding challenges from freeCodeCamp.

The goal is to practise problem-solving, strengthen my Python fundamentals, and become more comfortable working with different programming concepts.

## Approach

I focus on understanding each problem before writing a solution. I also try to use approaches I understand and can explain rather than choosing a complicated solution just because it is shorter or more advanced.

Each challenge includes a brief explanation of the approach used and why I chose it.

## Progress

| Category | Details |
|---|---|
| Challenges completed | 46 |
| Challenge period | August–September 2025 |
| Language | Python |
| Status | In progress |

> **Tip:** The [Completed Challenges](#completed-challenges) section and each individual solution are collapsed into clickable dropdowns, so you can reach the end of this README without scrolling through every challenge.

---

## Completed Challenges

<details>
<summary><b>Click to expand all completed challenges (46)</b></summary>

Choose a month, then click any challenge to view its approach and reasoning.

### August-2025

- <details>
  <summary><a id="august-11--vowel-balance" name="august-11--vowel-balance"></a><b>August 11 – Vowel Balance</b> — [`August-11_VowelBalance.py`](August-2025/August-11_VowelBalance.py)</summary>

  **Approach**

  Convert the string to lowercase and divide it into two halves. Count the vowels in each half using dictionaries, then compare the totals. For strings with an odd number of characters, the middle character is excluded.

  **Why I Chose This Approach**

  Splitting the string makes it easier to compare both sides independently. Dictionaries provide a straightforward way to keep track of vowel counts.

  </details>

- <details>
  <summary><a id="august-12--base-check" name="august-12--base-check"></a><b>August 12 – Base Check</b> — [`August-12_BaseCheck.py`](August-2025/August-12_BaseCheck.py)</summary>

  **Approach**

  Create collections containing digits and letters, then use the requested base to determine which characters are valid. Convert each character to uppercase before checking whether it belongs to the allowed characters for that base.

  **Why I Chose This Approach**

  Using a collection of valid characters makes validation simple and avoids separate conditions for every possible base.

  </details>

- <details>
  <summary><a id="august-13--fibonacci-sequence" name="august-13--fibonacci-sequence"></a><b>August 13 – Fibonacci Sequence</b> — [`August-13_FibonacciSequence.py`](August-2025/August-13_FibonacciSequence.py)</summary>

  **Approach**

  Start with the initial Fibonacci numbers and repeatedly append the sum of the last two numbers until the required sequence length is reached. Handle cases where the requested length is zero or one separately.

  **Why I Chose This Approach**

  A list makes it easy to access the previous two numbers and build the sequence one value at a time.

  </details>

- <details>
  <summary><a id="august-14--space-jam" name="august-14--space-jam"></a><b>August 14 – SPACE JAM</b> — [`August-14_SPACEJAM.py`](August-2025/August-14_SPACEJAM.py)</summary>

  **Approach**

  Remove spaces from the original string, convert the remaining characters to uppercase, and join them with two spaces between each character.

  **Why I Chose This Approach**

  Python's string methods make this transformation straightforward without manually constructing the result character by character.

  </details>

- <details>
  <summary><a id="august-15--jbelmud-text" name="august-15--jbelmud-text"></a><b>August 15 – Jbelmud Text</b> — [`August-15_jbelmuText.py`](August-2025/August-15_jbelmuText.py)</summary>

  **Approach**

  Split the text into individual words. Keep the first and last characters of each word unchanged while sorting the characters in between. Reconstruct the words and join them back into a sentence.

  **Why I Chose This Approach**

  Working with individual words makes it easier to manipulate their middle characters without changing their outer characters.

  </details>

- <details>
  <summary><a id="august-16--anagram-checker" name="august-16--anagram-checker"></a><b>August 16 – Anagram Checker</b> — [`August-16_AnagramChecker.py`](August-2025/August-16_AnagramChecker.py)</summary>

  **Approach**

  Remove spaces and convert both strings to lowercase. Sort the characters in each string and compare the resulting lists.

  **Why I Chose This Approach**

  Sorting places the same characters in the same order when two strings are anagrams, making comparison simple.

  </details>

- <details>
  <summary><a id="august-17--targeted-sum" name="august-17--targeted-sum"></a><b>August 17 – Targeted Sum</b> — [`August-17_TargetedSum.py`](August-2025/August-17_TargetedSum.py)</summary>

  **Approach**

  Use a dictionary to store numbers already visited alongside their indexes. For each number, calculate the difference between the target and current number, and check whether that difference is already in the dictionary. If it is, return the two indexes.

  **Why I Chose This Approach**

  A dictionary allows previously encountered numbers to be looked up efficiently without repeatedly checking every possible pair.

  </details>

- <details>
  <summary><a id="august-18--factorializer" name="august-18--factorializer"></a><b>August 18 – Factorializer</b> — [`August-18_Factorializer.py`](August-2025/August-18_Factorializer.py)</summary>

  **Approach**

  Start with a result variable initialized to `1`. Loop through the required numbers and multiply each one into the running result.

  **Why I Chose This Approach**

  A simple loop makes the factorial calculation easy to follow and avoids unnecessary complexity.

  </details>

- <details>
  <summary><a id="august-19--sum-of-squares" name="august-19--sum-of-squares"></a><b>August 19 – Sum of Squares</b> — [`August-19_SumSquares.py`](August-2025/August-19_SumSquares.py)</summary>

  **Approach**

  Create a list containing the square of each number. Then loop through that list and add the values together.

  **Why I Chose This Approach**

  Separating the squaring and addition steps makes the process easier to understand and follow.

  </details>

- <details>
  <summary><a id="august-20--3-strikes" name="august-20--3-strikes"></a><b>August 20 – 3 Strikes</b> — [`August-20_3Strikes.py`](August-2025/August-20_3Strikes.py)</summary>

  **Approach**

  Loop through the required range of numbers, square each number, and convert the result to a string. Check whether the resulting string contains the character `3`.

  **Why I Chose This Approach**

  Converting the squared number to a string allows checking for a particular digit using a simple membership test.

  </details>

- <details>
  <summary><a id="august-21--mile-pace" name="august-21--mile-pace"></a><b>August 21 – Mile Pace</b> — [`August-21_MilePace.py`](August-2025/August-21_MilePace.py)</summary>

  **Approach**

  Separate the minutes and seconds, convert the pace into total seconds, and divide by the number of miles. Convert the result back into minutes and seconds, using zero-padding where necessary.

  **Why I Chose This Approach**

  Performing the calculation in seconds avoids complications when dividing minutes and seconds separately.

  </details>

- <details>
  <summary><a id="august-22--message-decoder" name="august-22--message-decoder"></a><b>August 22 – Message Decoder</b> — [`August-22_MessageDecoder.py`](August-2025/August-22_MessageDecoder.py)</summary>

  **Approach**

  Loop through each character in the message. Use `ord()` and `chr()` to shift alphabetic characters by the required amount. Apply modulo 26 to keep the shifted character within the alphabet and preserve the original letter's case. Leave non-alphabetic characters unchanged.

  **Why I Chose This Approach**

  Working with character codes makes it possible to shift letters mathematically without creating a separate lookup table.

  </details>

- <details>
  <summary><a id="august-23--unnatural-prime" name="august-23--unnatural-prime"></a><b>August 23 – Unnatural Prime</b> — [`August-23_UnaturalPrime.py`](August-2025/August-23_UnaturalPrime.py)</summary>

  **Approach**

  Convert negative numbers to their positive equivalents, then reject values smaller than 2. Loop through possible divisors and check whether the number can be divided evenly. If a divisor is found, the number is not prime.

  **Why I Chose This Approach**

  Checking divisibility is a direct way to determine whether a number has factors other than 1 and itself.

  </details>

- <details>
  <summary><a id="august-24--character-battle" name="august-24--character-battle"></a><b>August 24 – Character Battle</b> — [`August-24_CharacterBattle.py`](August-2025/August-24_CharacterBattle.py)</summary>

  **Approach**

  Create a dictionary assigning strength values to lowercase letters, uppercase letters, and digits. Use `zip()` to compare characters at corresponding positions in both armies. Retrieve their strengths using dictionary lookups and count the wins. Finally, compare army sizes to determine whether either army retreats before checking the battle results.

  **Why I Chose This Approach**

  A dictionary keeps the character strength values organized, while `zip()` makes it easy to compare corresponding characters without manually managing indexes.

  </details>

- <details>
  <summary><a id="august-25--reverse-parentheses" name="august-25--reverse-parentheses"></a><b>August 25 – Reverse Parentheses</b> — [`August-25_ReverseParenthesis.py`](August-2025/August-25_ReverseParenthesis.py)</summary>

  **Approach**

  Use a `while` loop to process the string until no opening parentheses remain. Use `rfind()` to locate the innermost opening parenthesis, find its matching closing parenthesis, and reverse the text between them using slicing (`[::-1]`). Rebuild the string without those parentheses and repeat.

  **Why I Chose This Approach**

  Processing the innermost parentheses first makes nested parentheses easier to handle. String slicing also provides a simple way to reverse the selected section.

  </details>

- <details>
  <summary><a id="august-26--camel-case" name="august-26--camel-case"></a><b>August 26 – Camel Case</b> — [`August-26_CamelCase.py`](August-2025/August-26_CamelCase.py)</summary>

  **Approach**

  Replace hyphens and underscores with spaces, then split the string into words. Convert the first word to lowercase and capitalize the first character of each remaining word. Join everything together without spaces.

  **Why I Chose This Approach**

  Breaking the string into words makes it easier to apply different capitalization rules to the first word and the remaining words.

  </details>

- <details>
  <summary><a id="august-27--order-of-operations" name="august-27--order-of-operations"></a><b>August 27 – Order of Operations</b> — [`August-27_UnorderOfOperations.py`](August-2025/August-27_UnorderOfOperations.py)</summary>

  **Approach**

  Start with the first number as the running total. Process the remaining numbers from left to right, applying the operators in their given order. Use an index to cycle through the operators and reset it when necessary. Division uses floor division (`//`).

  **Why I Chose This Approach**

  A running total allows each operation to build on the previous result without needing separate calculations for every operator.

  </details>

- <details>
  <summary><a id="august-28--second-best" name="august-28--second-best"></a><b>August 28 – Second Best</b> — [`August-28_SecondBest.py`](August-2025/August-28_SecondBest.py)</summary>

  **Approach**

  Remove duplicate laptop prices using `set()` and sort the remaining values. Find the second-highest distinct price. If it exceeds the budget, search for the highest affordable price instead. Return `0` if no suitable option exists.

  **Why I Chose This Approach**

  Using a set removes duplicate prices, while sorting makes it easier to identify the highest and second-highest values.

  </details>

- <details>
  <summary><a id="august-29--candlelight" name="august-29--candlelight"></a><b>August 29 – Candlelight</b> — [`August-29_CandleLight.py`](August-2025/August-29_CandleLight.py)</summary>

  **Approach**

  Keep track of the total number of candles burned and the number of leftover candles. Inside a `while` loop, burn the available candles and add their leftovers to the running total. Use integer division (`//`) to calculate how many new candles can be made and modulo (`%`) to calculate remaining leftovers. Continue until there are no more candles to burn.

  **Why I Chose This Approach**

  A loop naturally represents the recycling process because each batch of new candles can be burned to produce more leftovers.

  </details>

- <details>
  <summary><a id="august-30--array-duplicates" name="august-30--array-duplicates"></a><b>August 30 – Array Duplicates</b> — [`August-30_ArrayDuplicates.py`](August-2025/August-30_ArrayDuplicates.py)</summary>

  **Approach**

  Create a set of unique values from the original array. Loop through those values and use `count()` to identify which ones appear more than once. Sort the resulting list of duplicates before returning it.

  **Why I Chose This Approach**

  Using a set prevents checking the same value multiple times, while `count()` makes it easy to identify repeated elements.

  </details>

- <details>
  <summary><a id="august-31--hex-generator" name="august-31--hex-generator"></a><b>August 31 – Hex Generator</b> — [`August-31_HexGenerator.py`](August-2025/August-31_HexGenerator.py)</summary>

  **Approach**

  Validate the requested dominant color (`red`, `green`, or `blue`). Generate a random value between 1 and 255 for the dominant channel, then generate two smaller values for the remaining channels. Arrange the values in RGB order according to the requested dominant color. Format each channel using `:02X` and combine them into a six-character hexadecimal color.

  **Why I Chose This Approach**

  Generating the RGB values separately makes it easier to control which color dominates. Python's hexadecimal formatting handles the conversion and ensures each channel occupies exactly two characters.

  </details>

### September-2025

- <details>
  <summary><a id="september-1--tribonacci-sequence" name="september-1--tribonacci-sequence"></a><b>September 1 – Tribonacci Sequence</b> — [`September-01_Tribonacci_Sequence.py`](September-2025/September-01_Tribonacci_Sequence.py)</summary>

  **Approach**

  Copy the starting sequence so the original list isn't modified. Handle requested lengths of zero, one, or two directly. For longer sequences, use a `while` loop to add the next value by summing the last three values until the list reaches the requested length.

  **Why I Chose This Approach**

  Using a list keeps the sequence together and makes the last three values easy to access. The loop extends the sequence until it reaches the required length.

  </details>

- <details>
  <summary><a id="september-3--pangram" name="september-3--pangram"></a><b>September 3 – Pangram</b> — [`September-03_Pangram.py`](September-2025/September-03_Pangram.py)</summary>

  **Approach**

  Convert both the sentence and the given letters to lowercase, then remove spaces and punctuation so only letters remain. Turn each string into a `set()` to remove repeated letters, sort the results, and compare the two sorted lists. If they match, the sentence uses every letter from the set and no others.

  **Why I Chose This Approach**

  Using sets removes duplicate letters, so only the letters themselves are compared and not how many times they appear. Sorting puts both collections in the same order, which makes the comparison simple.

  </details>

- <details>
  <summary><a id="september-4--vowel-repeater" name="september-4--vowel-repeater"></a><b>September 4 – Vowel Repeater</b> — [`September-04_VowelRepeater.py`](September-2025/September-04_VowelRepeater.py)</summary>

  **Approach**

  Loop through each character in the string while keeping a running count of the vowels found so far. When a vowel appears, increase the count, add the vowel to the result, then add its lowercase form repeated one fewer time than the current count. Characters that aren't vowels are added to the result unchanged.

  **Why I Chose This Approach**

  A counter makes it easy to track how many times each vowel should be repeated. Multiplying a string by a number in Python is a simple way to build the repeated characters without an extra loop.

  </details>

- <details>
  <summary><a id="september-8--acronym-builder" name="september-8--acronym-builder"></a><b>September 8 – Acronym Builder</b> — [`September-08_AcronymBuilder.py`](September-2025/September-08_AcronymBuilder.py)</summary>

  **Approach**

  Split the string into words and check each word in lowercase against a list of words to ignore (`a`, `for`, `an`, `and`, `by`, `of`), skipping them unless the word is the first word of the string. Take the first character of each remaining word, uppercase it, and join the characters together into one acronym with no spaces.

  **Why I Chose This Approach**

  Lowercasing only for the ignore check handles capitalized versions of those words, while comparing against the original first word makes sure the opening word is never skipped. Collecting the initials in a list and joining them at the end keeps the words in their original order.

  </details>

- <details>
  <summary><a id="september-9--unique-characters" name="september-9--unique-characters"></a><b>September 9 – Unique Characters</b> — [`September-09_AllUnique.py`](September-2025/September-09_AllUnique.py)</summary>

  **Approach**

  Loop through each character in the string and use `count()` to see how many times it appears. If any character appears more than once, return `False`. If the loop finishes without finding a repeat, return `True`.

  **Why I Chose This Approach**

  `count()` makes the check easy to read, and uppercase and lowercase letters are automatically treated as different characters, which is what the challenge asks for.

  </details>

- <details>
  <summary><a id="september-10--array-diff" name="september-10--array-diff"></a><b>September 10 – Array Diff</b> — [`September-10_ArrayDiff.py`](September-2025/September-10_ArrayDiff.py)</summary>

  **Approach**

  Return an empty list straight away if both arrays contain the same values once sorted. Otherwise combine both arrays into one list, keep only the values that appear once in the combined list, and return them sorted alphabetically.

  **Why I Chose This Approach**

  Combining the arrays means a value found in both will appear more than once, so one `count()` check is enough to filter out the shared values.

  </details>

- <details>
  <summary><a id="september-11--reverse-sentence" name="september-11--reverse-sentence"></a><b>September 11 – Reverse Sentence</b> — [`September-11_ReverseSentence.py`](September-2025/September-11_ReverseSentence.py)</summary>

  **Approach**

  Use `split()` with no arguments to break the sentence into words, which also ignores extra spaces. Add the words to a list, reverse the list with slicing (`[::-1]`), and join the words back together with a single space.

  **Why I Chose This Approach**

  `split()` already handles multiple spaces between words, and `join()` guarantees the result has exactly one space between each word.

  </details>

- <details>
  <summary><a id="september-12--screen-time" name="september-12--screen-time"></a><b>September 12 – Screen Time</b> — [`September-12_ScreenTime.py`](September-2025/September-12_ScreenTime.py)</summary>

  **Approach**

  Check the three rules in order: first see whether the maximum daily value is at least 10, then loop over every group of three consecutive days to check whether their average is at least 8, and finally check whether the average across all seven days is at least 6. Return `True` as soon as a rule is met, otherwise `False`.

  **Why I Chose This Approach**

  Checking the single-day rule first and returning early avoids extra work when a clear violation is found. Looping by index makes each three-day window straightforward to read, and dividing the total by the number of days keeps the weekly check concise.

  </details>

- <details>
  <summary><a id="september-13--missing-numbers" name="september-13--missing-numbers"></a><b>September 13 – Missing Numbers</b> — [`September-13_MissingNumbers.py`](September-2025/September-13_MissingNumbers.py)</summary>

  **Approach**

  Turn the array into a set to remove duplicates, then find its smallest and largest values. Loop through every number in that range and add the ones that are not in the set to the result list.

  **Why I Chose This Approach**

  A set makes the membership check quick and removes duplicates automatically. Looping through the range produces the missing numbers already in ascending order.

  </details>

- <details>
  <summary><a id="september-14--word-frequency" name="september-14--word-frequency"></a><b>September 14 – Word Frequency</b> — [`September-14_WordFrequency.py`](September-2025/September-14_WordFrequency.py)</summary>

  **Approach**

  Convert the paragraph to lowercase and split it into words. Strip commas, periods and exclamation marks from each word, then count how often each word appears using a dictionary. Sort the words by their counts from highest to lowest and return the first three.

  **Why I Chose This Approach**

  A dictionary is a natural way to keep a count for each word, and sorting by the stored counts makes it easy to pick the three most frequent.

  </details>

- <details>
  <summary><a id="september-15--thermostat-adjuster" name="september-15--thermostat-adjuster"></a><b>September 15 – Thermostat Adjuster</b> — [`September-15_ThermostatAdjuster.py`](September-2025/September-15_ThermostatAdjuster.py)</summary>

  **Approach**

  Compare the current temperature with the target using simple `if` checks: return `"heat"` when it is below the target, `"cool"` when it is above the target, and `"hold"` when the two are equal.

  **Why I Chose This Approach**

  The three possible outcomes map directly to the three comparison cases, so plain conditionals are clearer than any lookup or arithmetic.

  </details>

- <details>
  <summary><a id="september-16--sentence-capitalizer" name="september-16--sentence-capitalizer"></a><b>September 16 – Sentence Capitalizer</b> — [`September-16_SentenceCapitalizer.py`](September-2025/September-16_SentenceCapitalizer.py)</summary>

  **Approach**

  Uppercase the first character of the paragraph, then walk through the remaining characters while tracking the previous two. Capitalize a character when the two previous characters are a period followed by a space, or when the immediately previous character is sentence-ending punctuation (`.`, `!`, or `?`). Leave every other character unchanged.

  **Why I Chose This Approach**

  Looking back two characters handles sentences separated by a period and a space, while looking back one character handles repeated or directly adjacent `!` and `?` endings. Building the result as we go preserves all the original characters apart from the ones that need capitalizing.

  </details>

- <details>
  <summary><a id="september-18--fill-the-tank" name="september-18--fill-the-tank"></a><b>September 18 – Fill the Tank</b> — [`September-18_FillTank.py`](September-2025/September-18_FillTank.py)</summary>

  **Approach**

  Calculate the cost of a full tank and the cost of the fuel already in the tank by multiplying each amount by the price per gallon. Subtract the two to get the cost of filling the rest, then format it as a dollar amount with two decimal places.

  **Why I Chose This Approach**

  Working out both costs separately keeps each step clear, and an f-string with `:.2f` handles the rounding and formatting in one go.

  </details>

- <details>
  <summary><a id="september-19--photo-storage" name="september-19--photo-storage"></a><b>September 19 – Photo Storage</b> — [`September-19_PhotoStorage.py`](September-2025/September-19_PhotoStorage.py)</summary>

  **Approach**

  Convert both sizes to bytes using decimal units (`1 MB = 1,000,000 B` and `1 GB = 1,000,000,000 B`), divide the drive size by the photo size, and convert the result to an integer to drop any partial photo.

  **Why I Chose This Approach**

  Working in a single unit makes the division straightforward, and `int()` truncates the decimal part so that only whole photos are counted.

  </details>

- <details>
  <summary><a id="september-20--file-storage" name="september-20--file-storage"></a><b>September 20 – File Storage</b> — [`September-20_FileStorage.py`](September-2025/September-20_FileStorage.py)</summary>

  **Approach**

  Use a dictionary mapping `"B"`, `"KB"`, and `"MB"` to their byte equivalents, multiply the file size by the matching value, and divide the drive capacity in bytes (`drive_size_gb * 1,000,000,000`) by that size. Convert the result to `int()` to return the number of whole files.

  **Why I Chose This Approach**

  A dictionary replaces separate conversion branches for each unit, and converting both sizes to bytes means one division works for every unit.

  </details>

- <details>
  <summary><a id="september-21--video-storage" name="september-21--video-storage"></a><b>September 21 – Video Storage</b> — [`September-21_VideoStorage.py`](September-2025/September-21_VideoStorage.py)</summary>

  **Approach**

  Store byte equivalents for `"B"`, `"KB"`, `"MB"`, `"GB"`, and `"TB"` in a dictionary. Validate the video unit (`B`, `KB`, `MB`, or `GB`) and the drive unit (`GB` or `TB`), returning `"Invalid video unit"` or `"Invalid drive unit"` when either is unsupported. Convert both sizes to bytes, divide, and truncate with `int()` to count whole videos.

  **Why I Chose This Approach**

  Keeping all unit conversions in one dictionary makes the two calculations consistent, and checking each unit before converting gives a specific error message for the invalid input.

  </details>

- <details>
  <summary><a id="september-22--digits-vs-letters" name="september-22--digits-vs-letters"></a><b>September 22 – Digits vs Letters</b> — [`September-22_Digits_vs_Letters.py`](September-2025/September-22_Digits_vs_Letters.py)</summary>

  **Approach**

  Use `filter()` with `str.isalpha` and `str.isdigit` to pull the letters and the digits out of the string. Compare how many of each there are and return `"letters"`, `"digits"` or `"tie"`.

  **Why I Chose This Approach**

  The built-in string methods already know what counts as a letter or a digit, so other characters are ignored without extra conditions.

  </details>

- <details>
  <summary><a id="september-23--string-mirror" name="september-23--string-mirror"></a><b>September 23 – String Mirror</b> — [`September-23_StringMirror.py`](September-2025/September-23_StringMirror.py)</summary>

  **Approach**

  Remove every non-alphabetical character from both strings using `filter()` and `str.isalpha`. Reverse the first string with slicing and check whether it equals the second string.

  **Why I Chose This Approach**

  Cleaning both strings first means spaces and punctuation don't affect the result, and slicing makes the reversal a single step. Comparing case-sensitively keeps uppercase and lowercase letters distinct.

  </details>

- <details>
  <summary><a id="september-24--perfect-square" name="september-24--perfect-square"></a><b>September 24 – Perfect Square</b> — [`September-24_PerfectSquare.py`](September-2025/September-24_PerfectSquare.py)</summary>

  **Approach**

  Return `True` straight away if the number is `0`. Otherwise loop through a list of integers, multiply each one by itself, and return `True` if the result matches the number. If none match, return `False`.

  **Why I Chose This Approach**

  Multiplying integers by themselves follows the definition of a perfect square directly, so the logic is easy to explain.

  </details>

- <details>
  <summary><a id="september-25--2nd-largest" name="september-25--2nd-largest"></a><b>September 25 – 2nd Largest</b> — [`September-25_SecondLargest.py`](September-2025/September-25_SecondLargest.py)</summary>

  **Approach**

  Convert the array to a set and back to a list to remove duplicates, then find the largest value. Loop through the list again and keep track of the biggest number that is smaller than the largest one.

  **Why I Chose This Approach**

  Removing duplicates first makes sure the answer is the second largest distinct number, and a single loop avoids needing to sort the whole list.

  </details>

- <details>
  <summary><a id="september-26--caught-speeding" name="september-26--caught-speeding"></a><b>September 26 – Caught Speeding</b> — [`September-26_CaughtSpeeding.py`](September-2025/September-26_CaughtSpeeding.py)</summary>

  **Approach**

  Collect every speed that is above the limit into a list. Add up how far over the limit each of those speeds is, then divide by the number of speeding vehicles to get the average. If nobody was speeding, return `[0, 0]`.

  **Why I Chose This Approach**

  Separating the speeding vehicles from the rest makes it simple to count them and to calculate the average amount over the limit.

  </details>

- <details>
  <summary><a id="september-27--spam-detector" name="september-27--spam-detector"></a><b>September 27 – Spam Detector</b> — [`September-27_SpamDetector.py`](September-2025/September-27_SpamDetector.py)</summary>

  **Approach**

  Remove the formatting characters from the phone number and split it into the country code, area code and the two parts of the local number. Check each rule in turn: the country code, the area code range, whether the sum of the first three local digits appears in the last four, and whether any digit repeats four or more times in a row. Return `True` as soon as one rule matches, otherwise `False`.

  **Why I Chose This Approach**

  Breaking the number into its parts means each rule works on exactly the piece it needs. Returning early as soon as a rule matches keeps the logic easy to follow. For the repeated digits, checking whether a digit repeated four times appears in the number is a simple way to detect a run.

  </details>

- <details>
  <summary><a id="september-28--csv-header-parser" name="september-28--csv-header-parser"></a><b>September 28 – CSV Header Parser</b> — [`September-28_csvparser.py`](September-2025/September-28_csvparser.py)</summary>

  **Approach**

  Split the line at each comma and use `strip()` on every heading to remove leading and trailing whitespace. A list comprehension builds the cleaned list in one line.

  **Why I Chose This Approach**

  Splitting on commas gives the headings directly, and a list comprehension is a short and readable way to clean each one.

  </details>

- <details>
  <summary><a id="september-29--longest-word" name="september-29--longest-word"></a><b>September 29 – Longest Word</b> — [`September-29_Longest_word.py`](September-2025/September-29_Longest_word.py)</summary>

  **Approach**

  Remove the periods from the sentence and split it into words. Start with the first word as the longest, then loop through the rest and only replace it when a word is strictly longer.

  **Why I Chose This Approach**

  Only replacing the longest word when a longer one appears means that in a tie the first word is kept, as the challenge requires.

  </details>

- <details>
  <summary><a id="september-30--phone-number-formatter" name="september-30--phone-number-formatter"></a><b>September 30 – Phone Number Formatter</b> — [`September-30_PhoneNumberFormater.py`](September-2025/September-30_PhoneNumberFormater.py)</summary>

  **Approach**

  Convert the number to a string and build the formatted result in parts using its digit positions: the country code with a `+`, the area code inside parentheses, and the local number with a hyphen. Join the parts together to get `+D (DDD) DDD-DDDD`.

  **Why I Chose This Approach**

  Building each section separately makes it clear which digits go where and keeps the format easy to check.

  </details>

</details>

---

## License

This repository is primarily a personal learning archive of my solutions to freeCodeCamp's Daily Coding Challenges.
