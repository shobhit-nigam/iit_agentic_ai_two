import time
from concurrent.futures import ThreadPoolExecutor 

def download_document(document_id): 
    time.sleep(2) # simluated 
    return f"Document {document_id} downloaded"

with ThreadPoolExecutor(max_workers=3) as executor :
    results = list(
        executor.map(download_document, [101, 102, 103]) 
    )

print(results) 