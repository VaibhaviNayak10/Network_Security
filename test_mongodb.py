from pymongo import MongoClient
uri = "mongodb://nayakvaibhavinvk_db_user:Admin123@ac-dbzyxod-shard-00-00.tuvclrg.mongodb.net:27017,ac-dbzyxod-shard-00-01.tuvclrg.mongodb.net:27017,ac-dbzyxod-shard-00-02.tuvclrg.mongodb.net:27017/?ssl=true&replicaSet=atlas-13snkf-shard-0&authSource=admin"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)