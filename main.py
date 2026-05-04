
import requests
headers = { "Content-Type": "application/json", "X-API-Key": "YOUR_API_KEY_HERE" }

# headers = { "X-API-Key": "YOUR_API_KEY_HERE" }
# Get Me:

# import requests

# url = "https://api.slidespeak.co/api/v1/me"

# response = requests.get(url, headers=headers)
# print(response.json())

# -----------------------------------------------------------------------------------------------


# Get All Templates:


url = "https://api.slidespeak.co/api/v1/presentation/templates"

response = requests.get(url, headers=headers)
print(response.json())


# -----------------------------------------------------------------------------------------------


# Get Branded Templates

# url = "https://api.slidespeak.co/api/v1/presentation/templates/branded"


# response = requests.get(url, headers=headers)
# print(response.json())

# ------------------------------------------------------------------------------------------------

# Generate a Presentation:


# url = "https://api.slidespeak.co/api/v1/presentation/generate"

# payload = {
#   "plain_text": "Digital Marketing Strategies 2025",
#   "length": 10,
#   "template": "Modern",
#   "language": "English",
#   "fetch_images": True,
#   "tone": "professional",
#   "verbosity": "text-heavy",
#   "custom_user_instructions": "Focus on SEO, social media, and content marketing. Include statistics and trends."
# }

# response = requests.post(url, headers=headers, json=payload)
# print(response.json())

# ---------------------------------------------------------------------------------------------------


# Task Status

# url ="https://api.slidespeak.co/api/v1/task_status/9ebfc588-f542-412c-893d-de8679ec48d0"

# response = requests.get(url, headers=headers)
# print(response.json())


# -----------------------------------------------------------------------------------------------------------------------------------

# Download Presentation


# url = "https://api.slidespeak.co/api/v1/presentation/download/cmhp0oujm000squqlaajpcgzb"

# response = requests.get(url, headers=headers)
# data = response.json()
# print(data["url"])  # Short-lived download URL

# -----------------------------------------------------------------------------------------------------------------------------------

# Upload a document:


# url = "https://api.slidespeak.co/api/v1/document/upload"



# files = {
#     "file": ("Chad_DFP_Autocad Plan.pdf", open("D:\Slide_Generation_AI_Project\document\Chad_DFP_Autocad Plan.pdf", "rb"), "application/pdf"),
# }

# response = requests.post(url, headers=headers, files=files)
# print(response.json())


# url = "https://api.slidespeak.co/api/v1/document/upload"


# files = {
#     "file": (
#         "Electric Field Concepts by Slidesgo.pptx",  # The filename
#         open("D:\Slide_Generation_AI_Project\document\Electric Field Concepts by Slidesgo.pptx", "rb"),  # Path to your PPT file
#         "application/vnd.openxmlformats-officedocument.presentationml.presentation"  # MIME type for .pptx
#     ),
# }

# response = requests.post(url, headers=headers, files=files)
# print(response.json())

# # {'task_id': '1bd939e1-8750-474c-bc75-8619f75480ff'}


