from flask import Flask, render_template, request, jsonify
import json
from agent_logic import QuizAgent  # On importe ton "cerveau" IA

app = Flask(__name__)

# Initialisation de l'agent
agent = QuizAgent()

@app.route('/')
def index():
    # Route pour la page d'accueil
    return render_template('index.html')

@app.route('/quiz')
def quiz():
    # Route pour afficher l'interface du quiz (quiz.html)
    return render_template('quiz.html')

@app.route('/get_question', methods=['POST'])
def get_question():
    """
    RAO - Phase : Reason & Act
    L'agent analyse le profil et génère une question adaptée.
    """
    user_id = "apprenant_01" # ID statique pour le projet
    
    try:
        # L'agent utilise sa logique interne (LLM + Profil)
        question_data = agent.generate_adapted_question(user_id)
        
        # On récupère le niveau actuel pour l'affichage dans le badge
        with open('database.json', 'r') as f:
            profiles = json.load(f)
        question_data['difficulty'] = profiles[user_id]['niveau']
        
        return jsonify(question_data)
    except Exception as e:
        print(f"Erreur : {e}")
        return jsonify({"error": "Erreur lors de la génération"}), 500

@app.route('/submit_answer', methods=['POST'])
def submit_answer():
    """
    RAO - Phase : Observe
    L'agent évalue la réponse et met à jour sa mémoire (database.json).
    """
    data = request.json
    user_id = data.get('user_id')
    user_answer = data.get('answer')
    correct_answer = data.get('correct_answer')

    # L'agent traite l'observation et s'adapte
    result = agent.evaluate_and_update(user_id, user_answer, correct_answer)
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)