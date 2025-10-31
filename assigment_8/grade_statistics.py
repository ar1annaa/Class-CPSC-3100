
def main():
    
    # list to store the final grade for ALL students
    all_final_grades = []

    try:
        with open('student_grades.csv', 'r') as csv_file:
            lines = csv_file.readlines()

        # loop over the list 
        for line in lines[1:]:
            parts = line.strip().split(',')
            
            # averages for Tests and Exams
            
            # test1, Test2, Test3, Test4
            tests_list = parts[2:6]        
            test_average = average_subject(tests_list)
            
            exams_list = parts[6:8]        
            exam_average = average_subject(exams_list)
            
        
            discussion_score = int(parts[8])
            
            # parts[9] is the Project score
            project_score = int(parts[9])

          
            final_grade = weight_final_grade(test_average, exam_average, 
                                             discussion_score, project_score)

            # store the grade
            all_final_grades.append(final_grade)

        # analyze and print the summary 
        analyze_grade(all_final_grades)

    except FileNotFoundError:
        print(f"Error: The file 'student_grades.csv' was not found.")
    except IndexError:
        print(f"Error: A line in the file had missing data. Check the file format.")
    except ValueError:
        print(f"Error: Could not convert a grade to a number. Check file for non-numeric data.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        


def average_subject(subject_list):
    # calculates the average of a list of grades

    total = 0
    for grade_str in subject_list:
        total += int(grade_str)
        
    average = total / len(subject_list)
    return average



def weight_final_grade(test_avg, exam_avg, disc_score, proj_score):


    test_weight = 0.3
    exam_weight = 0.3
    discussion_weight = 0.2
    project_weight = 0.2

    # calculates the FINAL grade
    final_grade = (test_avg * test_weight) + \
                  (exam_avg * exam_weight) + \
                  (disc_score * discussion_weight) + \
                  (proj_score * project_weight)
                  
    return final_grade




def analyze_grade(grades_list):

    # counters for each grade bracket
    count_A = 0  # 90 or above 
    count_B = 0  # 80-89
    count_C = 0  # 70-79
    count_D = 0  # 60-69
    count_F = 0  # below 60

    # loop for the list of final grades
    for grade in grades_list:
        if grade >= 90:
            count_A += 1
        elif grade >= 80:
            count_B += 1
        elif grade >= 70:
            count_C += 1
        elif grade >= 60:
            count_D += 1
        else:
            count_F += 1


    print(f"Number of students with final grade 90 or above: {count_A}")
    print(f"Number of students with final grade 80-89: {count_B}")
    print(f"Number of students with final grade 70-79: {count_C}")
    print(f"Number of students with final grade 60-69: {count_D}")
    print(f"Number of students with final grade below 60: {count_F}")


main()
        
