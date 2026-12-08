# ---
# jupyter:
#   jupytext:
#     cell_metadata_filter: -all
#     formats: ipynb,py:percent
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
# ---

# %% [markdown]
# # Jurassic Wait - pipeline
# ## 0. Environment check

# %%
import os
import platform

import joblib
import matplotlib
import pandas as pd
import pymongo
import seaborn as sns
import sklearn

print("Python      :", platform.python_version())
print("pandas      :", pd.__version__)
print("scikit-learn:", sklearn.__version__)
print("pymongo     :", pymongo.__version__)
print("joblib      :", joblib.__version__)
print("matplotlib  :", matplotlib.__version__)
print("seaborn     :", sns.__version__)

# %%
from pymongo import MongoClient

MONGO_URI = os.environ.get("MONGO_URI", "mongodb://127.0.0.1:27017")
client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=3000)
try:
    client.admin.command("ping")
    print("MongoDB: connection OK")
except Exception as exc:
    print("MongoDB: connection FAILED ->", type(exc).__name__)
