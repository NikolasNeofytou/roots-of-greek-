from flask import Flask, jsonify, abort

app = Flask(__name__)

# Simple lexicon with a few Greek words and their roots and history
GREEK_LEXICON = {
    "λόγος": {
        "root": "λέγω",
        "meaning": "word, reason",
        "history": (
            "In classical Greek, 'λόγος' referred to reason or discourse and "
            "is the root for many English words like 'logic'."
        ),
        "based_on": ["λέγω (to say, to speak)"],
        "characteristics": "noun, masculine",
        "modifications": ["λόγοι (plural)"]
    },
    "δημοκρατία": {
        "root": "δῆμος + κράτος",
        "meaning": "rule of the people",
        "history": (
            "Coined in ancient Athens, combining 'δῆμος' meaning people and "
            "'κράτος' meaning power or rule."
        ),
        "based_on": ["δῆμος (people)", "κράτος (power)"],
        "characteristics": "noun, feminine",
        "modifications": ["δημοκρατίες (plural)"]
    }
}

@app.route("/word/<word>")
def word_info(word: str):
    key = word.lower()
    info = GREEK_LEXICON.get(key)
    if info is None:
        abort(404, description="Word not found")
    return jsonify({"word": key, **info})

if __name__ == "__main__":
    app.run(debug=True)
