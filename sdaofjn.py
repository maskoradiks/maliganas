from openai import OpenAI

client = OpenAI(
    api_key="jn_sk_uhdr7jbyfke9wsmjd40lx1oix7my86l4e9tco5ht",
    base_url="https://router.jet-night.com/api/v1"
)

try:
    response = client.chat.completions.create(
        model="jetnight-uncensored",
        messages=[
            {
                "role": "user",
                "content": "Hello!"
            }
        ],
        max_tokens=100
    )

    print(response.choices[0].message.content)

except Exception as e:
    print("ERROR:")
    print(e)