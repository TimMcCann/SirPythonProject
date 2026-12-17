import json
import csv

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


def write_district_csv(district_file_csv,db_list):
    # write output csv file
    header = ["district", "branch"]
    with open(district_file_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(db_list)









