from fastapi import FastAPI


app = FastAPI()


@app.post("/new-data")
def read_data_to_jf(data:dict):
    return read_tu_json(data)