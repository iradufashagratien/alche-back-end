# api

Python scripts that gather data from a REST API
(https://jsonplaceholder.typicode.com) about employees and their TODO lists.

## Files

* 0-gather_data_from_an_API.py : prints an employee TODO list progress
* 1-export_to_CSV.py : exports all tasks of an employee to USER_ID.csv
* 2-export_to_JSON.py : exports all tasks of an employee to USER_ID.json
* 3-dictionary_of_list_of_dictionaries.py : exports all tasks of all
  employees to todo_all_employees.json

## Usage

    ./0-gather_data_from_an_API.py 2
    ./1-export_to_CSV.py 2
    ./2-export_to_JSON.py 2
    ./3-dictionary_of_list_of_dictionaries.py
