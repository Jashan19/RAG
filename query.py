from sentence_transformers import SentenceTransformer
model=SentenceTransformer("all-miniLM-L6-v2")
def create_query(query):
    return model.encode(query)
# from PIL import Image
# import numpy as np
# import matplotlib.pyplot as pyplot
# image_path="image.png"
# img=Image.open(image_path)
# matrix=np.array(img)
# print("img matrix", matrix.shape)
# print("top 5x5 matrix", matrix[:5,:5])
