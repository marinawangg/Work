import re
import pandas as pd
import matplotlib.pyplot as plt
import numpy as nps

file = pd.read_csv("file1.csv")
runs_list = []

for column, row in file.iterrows():
    line = row.iloc[0]
    item_number = row.iloc[2]
    prod_hours = row.iloc[5]
    good_parts = row.iloc[7]
    scrap = row.iloc[8]

    for run in runs_list:
        if run[0] == line and run[1] == item_number:
            run[3] += good_parts
            run[4] += scrap
            break

    if re.search("LINE", str(line)):
        runs_list.append([line, item_number, prod_hours, good_parts, scrap, 0])

#item[0] = line
#item[1] = item_number
#item[2] = good_parts
#item[3] = scrap
#item[4] = ratio

for item in runs_list:
    if item[3] + item[4] !=0:
        item[5] = f"{(item[4]/ (item[3] + item[4])):.2%}"

for item in runs_list:
    print(item)

    #get all 




# Calculate times
# 1 week 7 days 7 times 
 
start_month = 5
end_month= 5

start_day = 1
end_day = 7

for item in runs_list:





# visualization here









# fig, axes = plt.subplots()

# y axis
# each unique item[0]
    # all entries that each unique item[0] has
        # with item[1] and item[4] listed 


# x axis is just time May 1-7 write manually




# ax.legend


# ax.set_xlabel
# ax.set_ylabel


# for label in labels:
#     ax.set_yticks([])

# ax.set_title("Scrap by Production Line")
# plt.show()



