<<<<<<< HEAD
# SkillHub: Student Opportunity & Skill Matching Hub

**Hackathon problem statement PS 05.** Match a student's skill profile or resume with internships, events and scholarships using embeddings, explain the match, and show deadlines.

## What it does
- Takes a resume (PDF or text) or manual skill tags, plus year and branch
- Picks out skills from the resume text
- Ranks opportunities by how well they match, using text embeddings and skill overlap
- Explains every match: skills you have, skills to learn, and the part of your resume that matched
- Shows deadlines with days left and colour-coded urgency (red, orange, green, expired)
- Filters by internship, event or scholarship, and sorts by best match or nearest deadline
- Shows a skill gap summary and exports deadlines to your calendar (.ics)

## How it works
1. **Parser** reads the resume and finds skills with a skills dictionary.
2. **Embeddings** turn the profile and every opportunity into vectors (sentence-transformers, with a TF-IDF fallback).
3. **Matcher** combines semantic similarity and skill overlap into a score, and applies eligibility rules (year and branch).
4. **Explainer** lists matched and missing skills and finds the closest line from the resume.
5. **Frontend** shows ranked cards with the explanation and the deadline badge.

## Tech stack
Python, FastAPI, sentence-transformers, scikit-learn, NumPy, HTML, CSS and JavaScript.

## How to run
```bash
cd python
pip3 install -r requirements.txt
python3 -m uvicorn main:app --reload --port 8000
```
Then open `front.html` in your browser. Check that the text under the button says "Mode: backend embeddings".

## Notes
- All opportunities are made-up **sample data** for the demo.
- If the server is off, the page falls back to a simple built-in matcher.

## Team
- Team name: Team Goat
- Member 1: Bibek Yadav (backend)
- Member 2: Charan H G(ML and NLP)
- Member 3: Devansh Meena (frontend and data)
=======
# skillhub
>>>>>>> 5c6e550c0cf75e184391277a8e57c733fc8925c8
