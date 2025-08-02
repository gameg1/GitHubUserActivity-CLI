import json,sys,urllib
import requests
#GitHub REST API endpoints for events :https://docs.github.com/en/rest/activity/events?apiVersion=2022-11-28


#get username


#fetch recent activity of GitHub user using Github API
website = "https://api.github.com/users/"

def main():
    username = sys.argv[1]
    github_info = get_user_info(username)
    if github_info:
        for task in github_info:
            #print(task["repo"]["name"])
            #TODO: Fill this out
            match task["type"]:
                case "CommitCommentEvent":
                    print(f"Created a comment at {task["repo"]["name"]}")
                case "CreateEvent":
                    print(f"{username} created {task["repo"]["name"]}")
                case "DeleteEvent":
                    print(f"deleted events from {task["repo"]["name"]}")
                case "IssuesEvent":
                    print(f"created issue {task["payload"]["issue"]["number"]}")
                case "PullRequestEvent":
                    print(f"reviewed pull request {task["payload"]["pull_request"]["number"]}")
                case "PullRequestReviewCommentEvent":
                    print(f"commented on pull request {task["payload"]["pull_request"]["number"]}")
                case "PullRequestReviewTreadEvent":
                    print(f"created pull request {task["payload"]["pull_request"]["number"]}")
                case "PushEvent":
                    print(f"Pushed {len(task["payload"]["commits"])} commits to {task["repo"]["name"]}")
                case "WatchEvent":
                    print(f" started to watch {task["repo"]["name"]}")
                case _ :
                    print(f"Unknown event: {task["type"]}")

#check if user is valid

# if user is valid, Parse the JSON file and Display the information to the terminal
# TODO: Replace requests with build in libary to do the same job
def get_user_info(username:str):
    url = f"{website}{username}/events"
    responce = requests.get(url) # Returns a responce object
    #responce object contains a status code
    if responce.status_code == 200: # 200 means OK
        # responce is a json format
        # TODO: make sure the username is correct
        github_data = responce.json() # Turns responce into a python dictonary
        return github_data
    else:
        print(f"failed to retreve data: {responce.status_code}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        main()
    else:
        print("please provide a GitHub username as a comand line argument.")