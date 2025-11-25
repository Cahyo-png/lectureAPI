from fastapi import FastAPI, HTTPException
import pandas as pd
import psycopg2

# create FastAPI object
app = FastAPI()


def getConnection():
    # create connection
    conn = psycopg2.connect(
        dbname="neondb", 
        user="neondb_owner", 
        password="npg_sLfVg8iW4EwO",
        host="ep-steep-water-a102fmjl-pooler.ap-southeast-1.aws.neon.tech",
    )

    return conn


@app.get('/')
async def getWelcome():
    return {
        "msg": "sample-fastapi-pg"
    }

# endpoint untuk menampilan data dari csv
@app.get('/data/lokasi')
def getData(lokasi: str):
    # membaca data csv
    df = pd.read_csv('data.csv')

    # filter
    result = df.loc[df.lokasi == lokasi]

    #handle error
    #jika datanya kosong/ga ketemu -> return error 404
    if result.shape[0] == 0:
        raise HTTPException(status_code=404, detail="Data Not Found")

    #response
    return df.to_dict(orient="records")

@app.get("/profile")
async def getProfiles():
    # get connection to db
    connection = getConnection()
    
    df = pd.read_sql("SELECT * FROM PROFILES;", connection)
    
    return df.to_dict(orient="records")


# @app.get(...)
# async def getProfileById():
#     pass


# @app.post(...)
# async def createProfile():
#     pass


# @app.patch(...)
# async def updateProfile():
#     pass


# @app.delete(...)
# async def deleteProfile():
#     pass
