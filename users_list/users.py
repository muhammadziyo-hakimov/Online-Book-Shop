import json

def get_users():
    try:
        with open('users_list/users.json', 'r') as f:
            users = json.load(f)
    except:
        users = []
    
    return users

def add_user(users):
    with open('users_list/users.json', 'w') as f:
        json.dump(users, f, indent=4)

def ch_ids():
    c = []
    u = get_users()

    for i in u:
        c.append(i['chat_id'])
        
    return c

print(get_users())