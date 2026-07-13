import json

#function to load data from a json file

def load_data(filename):
    with open(filename , "r") as f:
        return json.load(f)
    
# function to find pages you may like based on friends' liked pages

def find_pages_you_may_like(user_id , data):
    #dictionary to store user interactions with pages

    user_pages = {}
    #Populate the user_pages dictionary with each users liked pages
    for user in data["users"]:
        user_pages[user["id"]] = set(user["liked_pages"])

    # if user_id is not found in the user_pages dictionary, return an empty list
    if user_id not in user_pages:
        return []
    user_liked_pages = user_pages[user_id] # get the liked pages of the user how is it work? here is the explanation: we are getting the liked pages of the user with the given user_id from the user_pages dictionary. This allows us to know which pages the user has already liked, so we can avoid recommending those pages again.

    page_suggestions = {}

    #Iterate through the user's friends to find pages they have liked
    for other_user , pages in user_pages.items(): #here , we are iterating through the user_pages dictionary to access each user's liked pages. The variable other_user represents the id of the other user, and pages represents the set of pages that the other user has liked. 
        if other_user != user_id:
            shared_pages = user_liked_pages.intersection(pages) #here , we are finding the common pages liked by both the user and their friends. The intersection method is used to find the shared pages between the user's liked pages and the other user's liked pages.

        for page in pages:
            if page not in user_liked_pages: #here , we are checking if the page is not already liked by the user. If the page is not in the user's liked pages , it means that the user has not liked that page yet, and we can consider it as a potential suggestion.
                page_suggestions[page] = page_suggestions.get(page, 0) + 1 #here , we are counting the number of friends who have liked each page. If the page is not already in the page_suggestions dictionary, we initialize its count to 0 and then increment it by 1 for each friend who has liked that page.get is used to retrieve the current count of the page from the dictionary, and if the page is not found, it returns 0 as the default value.

    # Sort the suggested pages based on the number of friends who liked them in descending order
    sorted_suggestions = sorted(page_suggestions.items() , key= lambda x: x[1] , reverse = True) #here , we are sorting the suggested pages based on the number of friends who liked them. The sorted function is used to sort the items in the page_suggestions dictionary. The key parameter specifies that we want to sort based on the second element of each item (the count of friends who liked the page). The reverse=True argument ensures that the sorting is done in descending order, so pages with more friends liking them appear first.
    return [(page_id, score) for page_id, score in sorted_suggestions] #here , we are returning a list of page ids and scores from the sorted suggestions. The list comprehension iterates through the sorted_suggestions and extracts both the page ids and their corresponding scores. This gives us a list of pages that the user may like based on their friends' preferences.

data = load_data("massive_data.json")
user_id = 1 # Example: Finding page suggestions for user with ID 1
page_recommendations = find_pages_you_may_like(user_id , data)
print(f"Pages You May Like for User {user_id}: {page_recommendations}")



 


