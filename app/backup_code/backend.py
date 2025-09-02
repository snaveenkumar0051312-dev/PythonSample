# import sqlite3
# from typing import Any
# from contextlib import contextmanager
# from app.datatypes import SavedData

# class DataBase:
#     def connect_to_db(self):
#         self.connection = sqlite3.connect('sqlite.de',check_same_thread=False)
#         self.cursor = self.connection.cursor()


#     def Create_Table(self):
#         self.cursor.execute("""
#                CREATE TABLE IF NOT EXISTS apiData
#                (id INTEGER PRIMARY KEY,
#                 name TEXT,
#                 age INTEGER,
#                 address TEXT) """)
#         self.connection.commit()

        
#     def Add_Data(self, data: SavedData) -> int:
#         self.cursor.execute("SELECT MAX(id) FROM apiData")
#         result = self.cursor.fetchone()[0]
         
        
#     # Handle first insert (result is None)
#         new_id = (result or 0) + 1

#         self.cursor.execute("""INSERT INTO apiData VALUES (:id, :name, :age, :address)
#                             """,{
#                                 "id": new_id,
#                                 **data.model_dump(),
#                             })
#         self.connection.commit()

#         return new_id
    

#     def Get_Data(self, id: int) -> dict[str, Any]:
#       self.cursor.execute("""SELECT * FROM apiData WHERE id = :id""", {"id": id})
#       row = self.cursor.fetchone()

#       if row is None:
#         return {
#             "error": f"No data found for id {id}"
#         }

#       return {
#         "id": row[0],
#         "name": row[1],
#         "age": row[2],
#         "address": row[3]
#       }
            
#     def Update_Data(self, id :int, data:SavedData) -> dict[str, Any]:
#         self.cursor.execute("""UPDATE apiData SET name= :name, age= :age, address= :address WHERE id = :id
#                             """, {
#                                 "id": id,
#                                 **data.model_dump()
#                             })
#         self.connection.commit()
#         return self.Get_Data(id)
        

#     def Delete_Data(self, id : int):
#         self.cursor.execute("DELETE FROM apiData WHERE id = :id ",(id,)
#         )
#         self.connection.commit()

#     def Get_AllData(self) -> list[dict[str, Any]]:
#         self.cursor.execute("""SELECT * FROM apiData""")
#         rows = self.cursor.fetchall()
#         data = []
#         for row in rows:
#           data.append({
#             "id": row[0],
#             "name": row[1],
#             "age": row[2],
#             "address": row[3],
#         })
#         return data
    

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



# with manage_db() as db:
#     print(db.Get_Data(1))



