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
        for task in github_info:
            #print(task["repo"]["name"])
            #TODO: Fill this out
            match task["type"]:
                case "CommitCommentEvent":
                    print(f"Created a comment at {task["repo"]["name"]}")
                case "CreateEvent":
                    print(f"")
                case "DeleteEvent":
                    print(f"")
                case "ForkEvent":
                    print(f"")
                case "GollumEvent":
                    print(f"")
                case "IssuesEvent":
                    print(f"")
                case "MemberEvent":
                    print(f"")
                case "PublicEvent":
                    print(f"")
                case "PullRequestEvent":
                    print(f"")
                case "PullRequestReviewCommentEvent":
                    print(f"")
                case "PullRequestReviewTreadEvent":
                    print(f"")
                case "PushEvent":
                    print(f"Pushed {len(task["payload"]["commits"])} commits to {task["repo"]["name"]}")
                case "ReleaseEvent":
                    pass
                case "SponsorshipEvent":
                    pass
                case "WatchEvent":
                    pass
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
    main()