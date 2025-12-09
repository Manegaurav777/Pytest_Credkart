import configparser

config = configparser.RawConfigParser()
config.read("C:\\Users\\ASUS\\upload_677d3d29-c184-4e95-8fe5-9ea405142aa9\\Pytest_Credkart - Copy - Copy\\Configuration\\config.ini")


class Readconfig:

    @staticmethod
    def getLoginUrl():
        LoginUrl = config.get('user_info', 'loginUrl')
        return LoginUrl

    @staticmethod
    def getRegistrationUrl():
        RegistrationUrl = config.get('user_info', 'RegistrationUrl')
        return RegistrationUrl

    @staticmethod
    def getUsername():
        Username = config.get('user_info', 'User_email')
        return Username

    @staticmethod
    def getPassword():
        Password = config.get('user_info', 'Password')
        return Password
