import requests # Import the requests library to make HTTP requests

endpoints = 'https://api.mcsrvstat.us/3/<address>' # Defined the API endpoint to fetch from

try:
    response = requests.get(endpoints) #Initiate a GET request to the specified endpoint and stored in in the variable 'response'
    if response.status_code == 200: # Checks if the request was successful with status code 200
        print("Data fetched successfully!") # Prints a success message if successful
        data = response.json()
        print(data['ip']) # Extracts the 'ip' field from the JSON response and prints it
        f = open("ip.txt", "w") # Creates a new filed named 'ip.txt' to align with Task 3.2
        f.write(data['ip'])
    else:
        print(f"Failed to fetch data. Status code: {response.status_code}") # Prints an error message if the request was not successful with status code
except requests.exceptions.RequestException as e: # Catches any exceptions that occur during the HTTP request and prints an error message
        print(f"An error occurred: {e}")