import json

#Lets write a function to load a data 

def Load_data(file_name):
    with open(file_name, 'r') as f:
        data = json.load(f)
    return data

data = Load_data('data.json')
print(data)
print(type(data))

# Write a function to display users and their connections :

def display_users_connections(data):
    print("Users And Their Connections:")

    for user in data['users']:
        print(f"ID: {user['id']} - Name : {user['name']} is friends with : {user['friends']} and liked pages are : {user['liked_pages']}")

    print("\n Pages Information '_'")

    for page in data['pages']:
         print(f"{page['id']} : {page['name']}")

print(display_users_connections(data))
   