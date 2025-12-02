
# 7 rows counting down 
for row_num in range(7, 0, -1):

   
    stars_for_this_row = ""


    for star in range(row_num):
        # instead of printing, add one asterisk to the string.
        stars_for_this_row += "*"


    # automatically adds a newline at the end.
    print(stars_for_this_row)
