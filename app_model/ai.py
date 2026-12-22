from openai import OpenAI, OpenAIError

AI_PROVIDER = "groq"

AI_SETTINGS = {
    "groq": {
        "base_url": "https://api.groq.com/openai/v1",
        "model": "openai/gpt-oss-120b"
    }
}

SYSTEM_PROMPT = (
    "You are a careful data assistant. Answer using only the dataset summary. "
    "If the answer is unavailable, say so. Keep answers short."
)


def build_data_summary(df, sample_rows=5):
    lines = [
        f"The dataset has {len(df)} rows and these columns: {', '.join(df.columns)}."
    ]

    numbers = df.select_dtypes("number").drop(
        columns=["row_id"], errors="ignore"
    )

    if not numbers.empty:
        lines.append("Numeric columns:")
        lines.append(
            numbers.describe().loc[["count", "mean", "min", "max"]]
            .round(2).to_string()
        )

    lines.append(f"First {sample_rows} rows:")
    lines.append(df.head(sample_rows).to_string(index=False))

    return "\n".join(lines)


def make_client(api_key):
    settings = AI_SETTINGS[AI_PROVIDER]
    return OpenAI(api_key=api_key, base_url=settings["base_url"])


def ask_ai(question, df, api_key=None, history=None, client=None):
    if client is None:
        if not api_key:
            return "No API key found."
        client = make_client(api_key)

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "system", "content": build_data_summary(df)},
    ]

    messages += history or []
    messages.append({"role": "user", "content": question})

    try:
        response = client.chat.completions.create(
            model=AI_SETTINGS[AI_PROVIDER]["model"],
            messages=messages,
            temperature=0.2,
        )
    except OpenAIError as error:
        return f"The AI service returned an error: {error}"

    return response.choices[0].message.content
