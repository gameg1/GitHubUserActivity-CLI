import json,argparse
import requests
#GitHub REST API endpoints for events :https://docs.github.com/en/rest/activity/events?apiVersion=2022-11-28
# Will require the use of regular expressions


#get username


#fetch recent activity of GitHub user using Github API
website = "https://api.github.com/users/"

def main():
    github_info = get_user_info("gameg1")
    if github_info:
        with open("./github_info.json","w") as file:
            json.dump(github_info,file, indent= 4)
#check if user is valid

# if user is valid, Parse the JSON file and Display the information to the terminal

def get_user_info(username:str):
    url = f"{website}{username}/events"
    responce = requests.get(url) # Returns a responce object
    #responce object contains a status code
    if responce.status_code == 200: # 200 means OK
        # responce is a json format
        github_data = responce.json() # Turns responce into a python dictonary
        return github_data
    else:
        print(f"failed to retreve data: {responce.status_code}")

if __name__ == "__main__":
    main()