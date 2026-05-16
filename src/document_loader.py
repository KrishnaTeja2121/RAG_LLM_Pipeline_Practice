from pathlib import Path

def load_documents(data_dir:str="data")->list[dict]:
    documents=[]
    data_path=Path(data_dir)

    for file_path in data_path.glob("*.txt"):
        text=file_path.read_text(encoding="utf-8")

        documents.append({
            "text":text,
            "metadata":{
                "source":file_path.name,
                "path":str(file_path),
            },
        })
    return documents