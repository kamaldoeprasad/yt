from google import genai

client = genai.Client(api_key="AIzaSyDgcVD1ZEW6ecMjF6rQ6MDNMGFljpN1NsM")

response = client.models.generate_content(
    model="gemini-2.5-flash", contents="Write a script for a devtional video involving hindu god in a child form, with a length of 8 seconds"
)
print(response.text)