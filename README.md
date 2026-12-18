# SirPythonProject
## Introduction
This project is to demonstrate some code snippets.   

## Python Environment  
This solution used Python 3.12. Most Version 3's should work.  There are no other libs used. 

## Example 1
[DistrictBranch2CSV.py](Examples/DistrictBranch2CSV.py ) - 
  This program creates a csv file with "Branch,District" on each line. There are 179 branches. Not all branches are assigned a District. For those not assigned a District, then give them default District 86.       

| File | Type |    
| ---- | ---- |   
| District_Branch.json | Input |  
| District_Branch.csv | Output |   


  **NOTE:** The input file District_Branch.json contains 9 Districts - Each having many branches. See sample below.  
```json
{
   "1": [37, 45, 52, 55, 84, 109, 110, 129, 170],
   "2": [13, 14, 23, 49, 69, 95, 98, 102, 112],
   "3": [15, 77, 96, 113, 120, 136, 152, 160, 172],
   "4": [17, 65, 88, 92, 99, 106, 149, 157, 176],
   "5": [2, 7, 22, 47, 58, 73, 134, 147],
   "6": [8, 19, 34, 59, 101, 116, 128, 146, 171],
   "7": [103, 143, 145, 159, 161, 163, 169, 174],
   "8": [1, 4, 5, 16, 35, 51, 62, 142],
   "9": [20, 28, 32, 54, 85, 104, 119, 125]
}
```
And the output file (csv) sample below. Branch has to be first column for vlookup in excel to work.  
```cmd
branch,district
37,1
45,1
52,1
...
179,86
```  
   
# Appendix  
[Working With JSON Data in Python](https://realpython.com/python-json/)  

