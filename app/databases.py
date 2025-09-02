# import sqlite3
# from contextlib import contextmanager
# class DataBase:
#     def connect_to_db(self):
#         self.connection = sqlite3.connect('sqlite.de',check_same_thread=False)
#         self.cursor = self.connection.cursor()



#     def close(self):
#         self.connection.close()

# @contextmanager
# def manage_db():
#     print('start the connnection')
#     db = DataBase()
#     db.connect_to_db()
#     db.Create_Table()
#     yield db

#     print("exit the connection")

#     db.close()




