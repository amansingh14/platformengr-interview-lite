# ----------------------------------------------------------#
# To run the python script please set all 4 cli parameters. #
# ----------------------------------------------------------#
#  BUILD_NAME: ""
#  BUCKET: ""
#  PROJECT: ""
#  VERSION: ""
# ----------------------------------------------------------#
# Sample Command: 
#       BUILD_NAME="1.2.3" \
#       BUCKET="my_bucket" \
#       PROJECT="my_project" \
#       VERSION="v1.2.0" python config.py
# ----------------------------------------------------------#
import os, json

with open("config.json.tmpl", "r", encoding="utf-8") as f:
    content = f.read()

mapping = {
    "_BUILD_NAME_": os.environ.get("BUILD_NAME", "abc1234"),
    "_BUCKET_": os.environ.get("BUCKET", "gcs_mythd_bucket"),
    "_PROJECT_": os.environ.get("PROJECT", "my_new_project"),
    "_VERSION_": os.environ.get("VERSION", "v1.0")
}

for ph, value in mapping.items():
    content = content.replace(ph, value)

json.loads(content)

with open("config.json", "w", encoding="utf-8") as f:
     f.write(content)
