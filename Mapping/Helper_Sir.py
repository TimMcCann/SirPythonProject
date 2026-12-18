import json
import csv

from seaborn.external.docscrape import header

"""
Name: Help_Sir
Purpose: Supporting Functions
"""

def get_86_branches(max_branch_cnt, assigned_branch_list):
    """" for any branches not assigned a district, assign District 86"""
    max_cnt = max_branch_cnt +1
    full_branch_list = list(range(1,max_cnt))
    branch_86 = list(set(full_branch_list) - set(assigned_branch_list))
    district_86_list = []
    for branch in branch_86:
        district_86_list.append([86,branch])
    return district_86_list


def read_district_json(district_file_json):
    # read in Districts and parse branch's for one to one
    with open(district_file_json, "r", encoding="utf-8") as file:
        data = json.load(file)
    district_b_list = []
    for key, value in data.items():
        #print(f"{key}: {value}")
        for branch in list(value):
            district_b_list.append((key,branch))
    return district_b_list


def write_my_csv(file_csv_name,db_list, csv_header):
    # write output csv file
    with open(file_csv_name, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(csv_header)
        writer.writerows(db_list)









