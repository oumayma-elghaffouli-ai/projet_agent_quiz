import os
import json
from langchain_community.chat_models import ChatOllama # On change l'import
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser

class QuizAgent:
    def __init__(self):
        # Initialisation du cerveau LOCAL avec Ollama
        self.llm = ChatOllama(
            model="llama3", 
            temperature=0.7,
            format="json" # On force Ollama à répondre en JSON
        )
        self.memory_file = 'database.json'

    def _load_profiles(self):
        if not os.path.exists(self.memory_file):
            default = {"apprenant_01": {"nom": "Etudiant", "niveau": "débutant", "scores": [], "lacunes": []}}
            with open(self.memory_file, 'w') as f:
                json.dump(default, f)
        with open(self.memory_file, 'r') as f:
            return json.load(f)

    def _save_profiles(self, profiles):
        with open(self.memory_file, 'w') as f:
            json.dump(profiles, f, indent=4)

    def generate_adapted_question(self, user_id):
        profiles = self._load_profiles()
        profile = profiles.get(user_id)

        system_prompt = f"""
        Tu es un Agent Tuteur local. Ton but est d'aider l'élève à progresser.
        Profil : Niveau {profile['niveau']}, Scores {profile['scores']}.
        
        Génère une question de quiz sur l'IA au format JSON.
        Le JSON doit contenir : "question", "options" (liste), "reponse_correcte", "explication".
        """

        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("user", "Donne-moi une question adaptée.")
        ])

        chain = prompt | self.llm | JsonOutputParser()
        
        try:
            return chain.invoke({})
        except Exception as e:
            print(f"Erreur Ollama : {e}")
            return {
                "question": "Erreur de connexion à Ollama. Est-il lancé ?",
                "options": ["Oui", "Non"],
                "reponse_correcte": "Oui",
                "explication": "Lancez 'ollama serve' dans votre terminal."
            }

    def evaluate_and_update(self, user_id, user_answer, correct_answer):
        profiles = self._load_profiles()
        profile = profiles[user_id]
        is_correct = (user_answer.strip().lower() == correct_answer.strip().lower())
        profile['scores'].append(1 if is_correct else 0)

        # Logique d'adaptation
        if is_correct and sum(profile['scores'][-3:]) == 3:
            if profile['niveau'] == "débutant": profile['niveau'] = "intermédiaire"
        
        self._save_profiles(profiles)
        return {
            "is_correct": is_correct,
            "feedback": "Correct !" if is_correct else f"Faux, c'était : {correct_answer}",
            "new_level": profile['niveau']
        }