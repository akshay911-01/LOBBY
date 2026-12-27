user_db = {
    102 : {
        "user_id" : 102 ,
        "username" : "Akshay" ,
        "email" : "akshaysaithal@gmail.com",
        "is_online" :  True
    }
}
def get_user_from_db(user_id : int):
    user= user_db.get(user_id)
    if not user:
        return None 
    return user

def create_user_in_db(user_data):
    new_user_id = max(user_db.keys(), default = 100 ) + 1
    new_user = {
        "user_id" : new_user_id,
        "username" : user_data.username,
        "email" : user_data.email,
        "is_online" : False
    }
    user_db[new_user_id] = new_user
    return new_user