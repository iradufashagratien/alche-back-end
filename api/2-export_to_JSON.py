#!/usr/bin/python3
"""Exports the TODO list of an employee to a JSON file."""
import json
import requests
import sys


if __name__ == "__main__":
    url = "https://jsonplaceholder.typicode.com"
    user_id = sys.argv[1]
    user = requests.get("{}/users/{}".format(url, user_id)).json()
    username = user.get("username")
    todos = requests.get("{}/todos".format(url),
                         params={"userId": user_id}).json()
    data = {user_id: [{"task": task.get("title"),
                       "completed": task.get("completed"),
                       "username": username} for task in todos]}
    with open("{}.json".format(user_id), "w") as jsonfile:
        json.dump(data, jsonfile)
