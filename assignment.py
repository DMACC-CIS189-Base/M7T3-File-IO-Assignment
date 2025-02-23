# TODO 1: Delete this and add your docstring

#Imports - no need to modify
import os as os

# TODO 2: No need to modify this function, just read over what it does; then delete this TODO as you are done
def write_to_file(scores, name="some-student-name"):
     """
     Parameters
     ----------
     scores: list
         List of scores.
     name: str
         Student name.
     """

     if not name.isalpha():
          raise TypeError("Name can only contain chatacters a-z and A-Z; no spaces, numbers, etc")
     with open (f"{name}.txt", 'w') as f:
          for score in scores:
               f.write(f"{score}\n")

def read_from_file(filename):
    """
    Load scores from filename and return string containing filename,
    min score, max score and average score.

    Parameters
    ----------
    filename: str
        Name of file with scores, assumed to have .txt extension.

    Returns
    -------
    str
        String containing filename, min score, max score and average score.
    """
    
    scores_list = []
    
    # Open filename for reading. Load scores into list performing necessary
    # type conversions.
    
    with open (filename, 'r') as f:
         lines = [line.rstrip() for line in f]
    for line in lines:
        try:
              scores_list.append(int(line))
        except:
             print(f"Error casting on line: {line}")

    # TODO 3: Tdentify min, max and average score from scores_list.

    # TODO 4: Return string formatted as {filename}: min={min_score}, max={max_score} avg={avg_score:.2f}
    #Note round average score to 2 decimal places
    

def get_student_info():
    """
    Put docstring here.
    """
    # TODO 5: Create empty list to hold scores.
    

    # TODO 6: Prompt for student name (as input) here

    # Prompt for number of scores to enter.
    nbr_scores = int(input("How many scores do you wish to enter? "))

    # Iterate up to nbr_scores, prompting user to enter a score each time.
    for i in range(nbr_scores):
        # TODO 7: Prompt for score (as input), try to cast it to an int
        # If successful, append score to scores list initialized above.
        pass #<-- Delete this line when you start writing code <---

    # TODO 8 Pass student scores and name to write_to_file function.
    # eg: if you have the name stored as std_name, and your scores list is scores_list, then
    # call write_to_file(scores_list, std_name)



#Driver
if __name__ == "__main__":
     #Note if you run more than once you might need to delete your .txt files before running

    get_student_info() #Use John for the name; or modify the below read
    get_student_info() #Use Jack for the name; or modify the below read
    get_student_info() #Use Joe for the name; or modify the below read

    read_from_file("John.txt")
    read_from_file("Jack.txt")
    read_from_file("Joe.txt")