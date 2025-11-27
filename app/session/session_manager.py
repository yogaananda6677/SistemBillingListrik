class Session:
    current_user = None

    @classmethod
    def login(cls, user_data):
        cls.current_user = user_data

    @classmethod
    def logout(cls):
        cls.current_user = None

    @classmethod
    def is_logged_in(cls):
        return cls.current_user is not None

    @classmethod
    def get_user(cls):
        return cls.current_user