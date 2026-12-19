# Algorithms

This is a structured learning workspace for studying Donald Knuth's
*The Art of Computer Programming, Volume 1: Fundamental Algorithms*.

I am the teacher and you are the student.  We will progress through the
book in small, explained steps, and all code will remain here for practice,
review, debugging, and reuse.

## Structure

- `getting_started/`: how to study the material and use this workspace
- `basic_concepts/`: algorithms, mathematics, MIX, and programming techniques
- `information_structures/`: lists, trees, storage, and linked structures
- `random_numbers/`: random-number generation and testing
- `arithmetic/`: number systems and arithmetic algorithms
- `templates/`: reusable lesson, exercise, and review formats

## Teacher-student method

For each topic, we will use this sequence:

1. **Before reading**: identify the learning goal and vocabulary.
2. **First explanation**: explain the idea in plain language.
3. **Formal idea**: connect the explanation to mathematical notation.
4. **Hand trace**: work through a small example step by step.
5. **Implementation**: write Python code with comments for every meaningful step.
6. **Tests**: verify normal cases and edge cases.
7. **Complexity**: explain time, memory, and assumptions.
8. **Recall**: use a short review question or exercise.
9. **Your turn**: require you to explain or implement part of the topic.

The student should attempt before asking for the answer.  When stuck, the
teacher should provide the smallest hint that enables progress.

## Folder rules

- One topic folder contains one clearly defined section of the book.
- Every implementation has a corresponding README and tests.
- Every non-obvious line of code has a useful explanation.
- Notes distinguish observed facts, mathematical definitions, and guesses.
- Exercises are not marked complete merely because code runs.
- A topic is complete when the student can explain it, trace it, and implement
  it independently.
- Lessons begin with goals and vocabulary before formal explanations.
- Student attempts come before complete solutions.
- Misconceptions are recorded with their corrections.
- Lesson status and completion evidence are recorded in `progress.md`.

## Progress

Update [progress.md](progress.md) after each lesson.  New lessons should follow
[lesson-template.md](templates/lesson-template.md).

The complete working map is in [curriculum.md](curriculum.md).  The agreement
that defines our lessons is in [TEACHING.md](TEACHING.md).

## Running Tests

Run tests from the repository root:

```bash
python -m unittest discover -s . -p "test_*.py"
```

## Study style

This workspace is designed for learning, not only for producing code:

- Use casual, clear English.  Start with meaning, then add a formal term.
- Explain code as a sequence of ideas: "why this exists," "what it changes,"
  "what question it answers," and "what happens next."
- Treat comments as short lessons, not as mechanical translations of symbols.
- Avoid jargon before introducing it; define a term where it first appears.
- Include a sentence that connects an implementation to the book's idea.
- Read the explanation before the implementation.
- Trace at least one example by hand.
- Predict the result of every test before running it.
- Explain every loop step and why the loop eventually stops.
- Add comments for new operations, especially operations whose purpose is not
  obvious from their names.
- Add a focused test for every behavior a new function introduces.
- Keep implementation comments accurate and concise when code changes.
