
from pathlib import Path

import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load the AI embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Locate the CSV file
DATA_FILE = Path(__file__).parent / "opportunities.csv"


def match_opportunities(profile):

    # Read opportunities from CSV
    df = pd.read_csv(DATA_FILE).fillna("")

    student_skills = [
        skill.lower().strip()
        for skill in profile.get("skills", [])
    ]

    student_text = profile.get("text", "")

    # Combine student skills and resume text
    student_profile = " ".join(student_skills) + " " + student_text

    # Prepare opportunity descriptions
    opportunity_texts = []

    for _, row in df.iterrows():

        description = (
            str(row["title"]) + " " +
            str(row["description"]) + " " +
            str(row["required_skills"])
        )

        opportunity_texts.append(description)

    # Convert text into numerical embeddings
    all_texts = [student_profile] + opportunity_texts

    embeddings = model.encode(all_texts)

    # Compare student profile with opportunities
    similarities = cosine_similarity(
        [embeddings[0]],
        embeddings[1:]
    )[0]

    results = []

    for index, (_, row) in enumerate(df.iterrows()):

        required = [
            s.strip().lower()
            for s in str(row["required_skills"]).replace(",", ";").split(";")
            if s.strip()
        ]

        matched = [
            skill for skill in required
            if skill in student_skills
        ]

        missing = [
            skill for skill in required
            if skill not in student_skills
        ]

        # Calculate skill overlap
        overlap = len(matched) / max(len(required), 1)

        # Semantic similarity from embeddings
        semantic_score = max(0, float(similarities[index]))

        # Combine both scores
        final_score = (
            0.60 * semantic_score +
            0.40 * overlap
        ) * 100

        score = round(final_score, 1)

        reason = (
            f"You match {len(matched)} out of "
            f"{len(required)} listed skills."
        )

        if matched:
            reason += " Your matching skills include " + ", ".join(matched[:3]) + "."

        if missing:
            reason += " Skills to develop: " + ", ".join(missing[:3]) + "."

        eligibility = str(row.get("eligibility", ""))

        if eligibility:
            reason += " Please check the eligibility criteria: " + eligibility

        results.append({
            "id": str(row.get("id", index + 1)),
            "type": str(row["type"]).lower(),
            "title": str(row["title"]),
            "organization": str(row["organization"]),
            "description": str(row["description"]),
            "required_skills": required,
            "deadline": str(row["deadline"]),
            "location": str(row.get("location", "")),
            "link": str(row.get("link", "")) or None,
            "score": score,
            "matched": matched,
            "missing": missing,
            "evidence": student_text[:150] if semantic_score > 0.1 else "",
            "reason": reason,
            "eligible": True
        })

    # Sort highest matching opportunities first
    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results
