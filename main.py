from openai import OpenAI
import json
import re

client = OpenAI(api_key="")

def parse_question_file(filename):
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()
    pattern = re.compile(r"Q(.*?)AN(.*?)AN", re.DOTALL)
    matches = pattern.findall(content)
    questions = [] 
    model_answers = []
    for q, a in matches:
        questions.append(q.strip().replace("?", "").strip())
        model_answers.append(a.strip())
    return questions, model_answers

def parse_student_answers(filename):
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()
    pattern = re.compile(r"AN(.*?)AN", re.DOTALL)
    matches = pattern.findall(content)
    return [m.strip() for m in matches]

def grade_answer(question, model_answer, student_answer):
    system_prompt = """
You are an expert exam grader.
Rules:
- Grade based on meaning and correctness.
- Short but correct meaning = high score.
- Partially correct = medium score.
- Wrong = low.
Return ONLY valid JSON with keys:
{ "score": number, "feedback": "text" }
"""
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Question: {question}\nModel Answer: {model_answer}\nStudent Answer: {student_answer}"}
    ]
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0
        )
        output_text = response.choices[0].message.content
        try:
            result_json = json.loads(output_text)
            return result_json
        except:
            return {"score": 0, "feedback": output_text}
    except Exception as e:
        return {"score": 0, "feedback": f"Error: {str(e)}"}

questions_file = input("Enter the file name (Question) : ").strip()
students_file = input("Enter the file name (students answer) : ").strip()

questions, model_answers = parse_question_file(questions_file)
student_answers = parse_student_answers(students_file)

if len(student_answers) != len(questions):
    print("ERROR: student answers count does not match questions")
    exit()

print(f"Loaded {len(questions)} questions.")
print(f"Loaded {len(student_answers)} student answers.\n")
print("-------------------------------------------------------------------------------------------------")
print("                                               RESULTS")
print("-------------------------------------------------------------------------------------------------\n")

for i in range(len(questions)):
    result = grade_answer(questions[i], model_answers[i], student_answers[i])
    print(f"Question {i+1}\n")
    print(f"Grade : {result['score']}\n")
    print(f"note : {result['feedback']}\n")

print("-------------------------------------------------------------------------------------------------")
print("                                           END OF PROGRAM")
print("-------------------------------------------------------------------------------------------------\n")