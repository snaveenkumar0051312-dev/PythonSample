# from fastapi import FastAPI, HTTPException, status
# from typing import Any
# from app.database.session import Create_tables, sessionDep
# from app.backup_code.datatype import SavedData
# from app.backup_code.backend import DataBase
# from contextlib import asynccontextmanager
# from app.routers.router import master_routers

# @asynccontextmanager
# async def lifesapan_handler(app: FastAPI):
#     await Create_tables()
#     yield
#     print('stop server...')
 


# app = FastAPI(lifespan=lifesapan_handler)
# app.include_router(master_routers)
# db = DataBase()



# @app.get("/Naveen/all")
# def getData() -> list[dict[str, Any]]:
#     allData = db.Get_AllData()
#     return allData


# # @app.get("/Naveen")
# # def Naveen(id: int | None = None):
# #     if not id:
# #         return savedData
# #     if id not in savedData:
# #         return {
# #             'error':"Entered id does'nt exists"
# #         }
# #     return savedData[id]
# @app.get("/Naveen/{id}")
# def getDatas(id: int, session:sessionDep) -> dict[str, Any]:
#     Saves = session.get(SavedData, id)
#     if Saves is None:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="Entered ID doesn't exist"
#         )
#     return {
#         "id": id,
#         "data": Saves
#         }
 

# # @app.get("/praveen/{field}")
# # def getFieldData(field: str, id: int) -> dict[str, Any]:
# #     return {
# #         field: savedData[id][field]
# #         }

# @app.post('/Naveen_add')
# async def saveData(data: SavedData, session: sessionDep) -> dict[str, Any]:


#     # next_id =  "001"

#     # Create a new record with that id
#     new_data = SavedData(
#         name=data.name,
#         age=data.age,
#         address=data.address
#     )

#     session.add(new_data)
#     await session.commit()
#     await session.refresh(new_data)

#     return {
#         "id": new_data.age,
#         "status": status.HTTP_200_OK
#     }
# @app.put("/Naveen/{id}")
# async def updateData(id: int, data: SavedData, session: sessionDep) -> dict[str, Any]:
#     # Step 1: Fetch existing record
#     saved = await session.get(SavedData, id)
#     if not saved:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="Entered ID doesn't exist"
#         )

#     # Step 2: Update fields from incoming data
#     update_data = data.model_dump(exclude_unset=True)  # only update provided fields
#     for key, value in update_data.items():
#         setattr(saved, key, value)

#     # Step 3: Commit changes
#     session.add(update_data) #note i change saved varible to update_data
#     await session.commit()
#     await session.refresh(update_data)#note i change saved varible to update_data

#     return {
#         "id": id,
#         "status": status.HTTP_200_OK,
#         "data": saved
#     }
# # @app.delete('/Naveen_drop')
# # def dropTable()-> dict[str,str]:
# #     result= db.deleteTable()
# #     return {
# #         "status":"success"
# #     }


# # @app.patch("/Naveen/{id}")
# # # def patchData(id: int, age: int | None = None, name: str |None = None, address: str | None = None)-> dict[str, Any]:
# # def pathchData(id: int, body: SavedData)-> dict[str, Any]:
# #     if body.age is not None:
# #         if not isinstance(body.age, int):
# #             raise HTTPException(
# #                 status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
# #                 detail="Age must be an integer"
# #             )
# #         if body.age <= 18:
# #             raise HTTPException(
# #                 status_code=status.HTTP_406_NOT_ACCEPTABLE,
# #                 detail="Age must be greater than 18"
# #             )
# #     savesData = savedData[id]
# #     savesData.update(body)

# #     # if name:
# #     #    savesData['name']= name
# #     # if age:
# #     #     savesData['age'] = age
# #     # if address:
# #     #     savesData['address'] = address
    
# #     savedData[id]= savesData
# #     return{
# #         'id': id,
# #         'status': status.HTTP_200_OK,
# #         'Updated data': savedData[id]
# #     }
# @app.delete("/Naveen/{id}")
# async def deleteData(self,id: int, session: sessionDep) -> dict[str, Any]:
#     saved = await session.get(SavedData, id)
#     if not saved:
#         raise HTTPException(status_code=404, detail="ID not found")

#     await self.session.delete(saved)
#     await session.commit()
#     return {
#         "status": status.HTTP_200_OK,
#         "details": f"Delete for ID {id} successful"
#     }
