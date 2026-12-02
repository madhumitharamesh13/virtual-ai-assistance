class Session:
    def __init__(self):
        self.user_name = None
        self.session_data = {}

    def set_user_name(self,name):
        self.user_name = name.strip().title()

    def get_user_name(self):
        return self.user_name

    def has_user_name(self):
        return self.user_name is not None

    def remember(self,key,value):
        self.session_data[key] = value

    def recall(self,key):
        return self.session_data.get(key)

    def clear_session(self):  
        self.user_name = None
        self.session_data.clear()

session = Session()