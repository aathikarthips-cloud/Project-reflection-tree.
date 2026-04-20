import json

# ---- Your JSON (fixed) ----
data = {
    "nodes": [
        {"id": "START", "type": "start", "text": "Good evening. Let’s take a few minutes to reflect on your day."},

        {"id": "A1_OPEN", "parentId": "START", "type": "question",
         "text": "How would you describe today overall?",
         "options": ["Productive", "Mixed", "Tough", "Frustrating"]},

        {"id": "A1_D1", "parentId": "A1_OPEN", "type": "decision",
         "rules": [
             {"if": ["Productive", "Mixed"], "goto": "A1_Q_HIGH"},
             {"if": ["Tough", "Frustrating"], "goto": "A1_Q_LOW"}
         ]},

        {"id": "A1_Q_HIGH", "type": "question",
         "text": "When things went well, what made it happen?",
         "options": ["I prepared well", "I adapted quickly", "Others supported me", "It just worked out"]},

        {"id": "A1_Q_LOW", "type": "question",
         "text": "When things didn’t go well, what was your instinct?",
         "options": ["Figure out what I could control", "Wait for someone to step in", "Push through anyway", "Feel stuck"]},

        {"id": "A1_D2", "type": "decision",
         "rules": [
             {"if": ["I prepared well", "I adapted quickly", "Figure out what I could control", "Push through anyway"], "goto": "A1_REF_INT"},
             {"if": ["Others supported me", "It just worked out", "Wait for someone to step in", "Feel stuck"], "goto": "A1_REF_EXT"}
         ]},

        {"id": "A1_REF_INT", "type": "reflection",
         "text": "You recognized your role in shaping outcomes today.",
         "signal": "axis1:internal"},

        {"id": "A1_REF_EXT", "type": "reflection",
         "text": "It felt like today was driven by external factors.",
         "signal": "axis1:external"},

        {"id": "SUMMARY", "type": "summary",
         "text": "Today, you showed {axis1} thinking."},

        {"id": "END", "type": "end",
         "text": "That’s it for today."}
    ]
}

# ---- Build lookup ----
nodes = {node["id"]: node for node in data["nodes"]}

# ---- Helper functions ----
def ask_question(node):
    print("\n" + node["text"])
    for i, opt in enumerate(node["options"], 1):
        print(f"{i}. {opt}")
    choice = int(input("Choose: ")) - 1
    return node["options"][choice]

def find_next_decision(answer, decision_node):
    for rule in decision_node["rules"]:
        if answer in rule["if"]:
            return rule["goto"]
    return None

# ---- Run flow ----
current = "START"
answers = {}
signals = {}

print(nodes["START"]["text"])

# A1 Flow
ans1 = ask_question(nodes["A1_OPEN"])
next_id = find_next_decision(ans1, nodes["A1_D1"])

ans2 = ask_question(nodes[next_id])
next_id2 = find_next_decision(ans2, nodes["A1_D2"])

ref = nodes[next_id2]
print("\n" + ref["text"])

# store signal
axis, value = ref["signal"].split(":")
signals[axis] = value

# Summary
summary = nodes["SUMMARY"]["text"].replace("{axis1}", signals.get("axis1", "balanced"))
print("\n" + summary)

# End
print(nodes["END"]["text"])