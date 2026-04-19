import pandas as pd


def clean_salary(value):
    """Convert salary text to a numeric annual salary."""
    if pd.isna(value):
        return 0

    text = str(value).strip().replace(",", "").replace("$", "")
    digits = ""
    for ch in text:
        if ch.isdigit() or ch == ".":
            digits += ch

    if digits == "":
        return 0
    return int(float(digits))


def clean_text(value):
    """Standardize text fields by stripping whitespace."""
    if pd.isna(value):
        return "Unknown"
    text = str(value).strip()
    if text == "":
        return "Unknown"
    return text


def clean_skills(value):
    """Standardize a skills cell into a comma-separated string."""
    if pd.isna(value):
        return ""

    raw_skills = str(value).split(",")
    cleaned = []
    for skill in raw_skills:
        skill_text = skill.strip()
        if skill_text != "":
            cleaned.append(skill_text)

    return ",".join(cleaned)


def clean_job_data(input_file, output_file):
    """Read raw job data, clean key columns, and save a new CSV."""
    data = pd.read_csv(input_file)

    required_columns = ["title", "company", "location", "role", "salary", "skills"]
    for column in required_columns:
        if column not in data.columns:
            raise ValueError(f"Missing required column: {column}")

    cleaned = data.copy()

    cleaned["title"] = cleaned["title"].apply(clean_text)
    cleaned["company"] = cleaned["company"].apply(clean_text)
    cleaned["location"] = cleaned["location"].apply(clean_text)
    cleaned["role"] = cleaned["role"].apply(clean_text)
    cleaned["salary"] = cleaned["salary"].apply(clean_salary)
    cleaned["skills"] = cleaned["skills"].apply(clean_skills)

    cleaned = cleaned.drop_duplicates()
    cleaned = cleaned.sort_values(by=["salary", "title"], ascending=[False, True])

    cleaned.to_csv(output_file, index=False)
    return cleaned


def summarize_data(data):
    """Print simple summary statistics for the cleaned dataset."""
    print("Total listings:", len(data))
    print("Average salary:", round(data["salary"].mean(), 2))
    print("Top locations:")
    print(data["location"].value_counts().head(5))
    print()

    all_skills = []
    for value in data["skills"]:
        pieces = str(value).split(",")
        for skill in pieces:
            skill_text = skill.strip()
            if skill_text != "":
                all_skills.append(skill_text)

    skill_series = pd.Series(all_skills)
    print("Top skills:")
    print(skill_series.value_counts().head(10))


def main():
    input_file = "jobs_raw.csv"
    output_file = "jobs_cleaned.csv"

    cleaned = clean_job_data(input_file, output_file)
    summarize_data(cleaned)
    print(f"Cleaned data saved to {output_file}")


if __name__ == "__main__":
    main()
