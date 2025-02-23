# Assignment-Starter-Repo-Template

TODO: Update the above to your repo name

## Instructions for students

- Implement your solutions in `assignment.py`
- The tests in `test_assignment.py` can be inspected but do not modify them

### Directions - Copy/Pasted from Canvas

Work  in assignment.py to:

Complete ```get_student_info``` which will
* prompt the user for a name input
* prompt the user for a number of scores, such as 3
* ask the user for scores a "number of scores time", store them in a list
* take the list of scores, and the name and call ```write_to_file```
  * Note: write_to_file should be already done for you
* later, complete ```read_from_file```
  * it should already be grabbing scores; and casting them to an int; review this code for a later assignment
  * figure out how to get the max, min, and average score from the read in list
  * print the output in the format ```"John.txt: min=70, max=90, avg=80.00"``` with average rounded to 2 decimal places
    * said another way, in the format ```{filename}: min={min_score}, max={max_score}, avg={avg_score:.2f}```