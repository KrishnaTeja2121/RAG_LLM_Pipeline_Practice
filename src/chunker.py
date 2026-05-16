def chunk_documents(documents:list[dict], chunk_size:int=500,overlap:int=100)->list[dict]:
    chunks=[]

    for doc in documents:
        text=doc["text"]
        metadata=doc["metadata"]

        start=0
        chunk_index=0

        while start < len(text):
            end=start+chunk_size
            chunk_text=text[start:end]

            chunks.append({
                "text":chunk_text,
                "metadata":{
                    **metadata,
                    "chunk_index":chunk_index,
                },
            })

            start+=chunk_size-overlap
            chunk_index+=1
    return chunks