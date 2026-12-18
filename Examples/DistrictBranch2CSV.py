from Mapping.Helper_Sir import (read_district_json,
                                write_my_csv,
                                get_86_branches)
""" Create csv file with "district", "branch" """

if __name__ == "__main__":
    print("start ")

    district_in_file = r"..\data\District_Branch.json"
    district_out_file = r"..\data\District_Branch.csv"
    maximum_branches = 179

    # read in Districts and branches. Flatten to "district,branch"
    district_list = read_district_json(district_in_file)

    # get branch data
    branch_elements = [row[1] for row in district_list]

    # get list of missing branches and assign District 86
    list_86 = get_86_branches(maximum_branches, branch_elements)
    full_list = district_list + list_86
    # flip columns district,branch to branch,district
    # branch has to be first column for excel vlookup to work
    final_district_list = [[row[1],row[0]] for row in full_list]

    # write output
    header = ["branch", "district"]
    write_my_csv(district_out_file,final_district_list, header)
    print(f"Created file: {district_out_file}")
