# Adaptive AI Quiz Agent

## Français

### Présentation
Adaptive AI Quiz Agent est une application web éducative qui utilise un agent IA pour générer des questions de quiz adaptées au niveau de l'apprenant.

L'application analyse le profil de l'apprenant, génère des questions sur l'intelligence artificielle, évalue les réponses et met à jour son niveau en fonction de ses résultats.

### Fonctionnalités
- Génération de questions de quiz avec un modèle de langage local.
- Adaptation du niveau selon les résultats de l'apprenant.
- Évaluation des réponses et retour immédiat.
- Sauvegarde des scores et du niveau dans un fichier JSON.
- Interface web développée avec Flask et Bootstrap.

### Technologies
- Python
- Flask
- LangChain
- Ollama
- Llama 3
- JSON
- HTML, CSS, JavaScript
- Bootstrap 5

### Prérequis
- Python installé.
- Ollama installé et opérationnel.
- Modèle Llama 3 disponible localement.

### Installation
1. Cloner le dépôt :
   git clone https://github.com/oumayma-elghaffouli-ai/projet_agent_quiz.git

2. Accéder au dossier :
   cd projet_agent_quiz

3. Créer un environnement virtuel :
   python -m venv .venv

4. Activer l'environnement :
   .\.venv\Scripts\Activate.ps1

5. Installer les dépendances :
   pip install -r requirements.txt

6. Lancer l'application :
   python app.py

L'application sera accessible à l'adresse :
http://127.0.0.1:5000

### Structure du projet
- pp.py : application Flask et routes API.
- gent_logic.py : logique de l'agent IA et adaptation du quiz.
- database.json : profil de démonstration et progression.
- 	emplates/ : interfaces HTML.
- equirements.txt : dépendances Python.

### Remarque
Ollama et le modèle Llama 3 doivent être installés et disponibles localement pour générer les questions. Le fichier database.json contient uniquement des données de démonstration.

---

## English

### Overview
Adaptive AI Quiz Agent is an educational web application that uses an AI agent to generate quiz questions adapted to each learner's level.

The application uses learner profile information, generates Artificial Intelligence quiz questions, evaluates answers, and updates the learner's level based on performance.

### Features
- AI-powered quiz question generation using a local language model.
- Adaptive difficulty based on learner performance.
- Answer evaluation and immediate feedback.
- Progress and score storage in a JSON file.
- Web interface built with Flask and Bootstrap.

### Technologies
- Python
- Flask
- LangChain
- Ollama
- Llama 3
- JSON
- HTML, CSS, JavaScript
- Bootstrap 5

### Requirements
- Python installed.
- Ollama installed and running.
- Llama 3 model available locally.

### Installation
1. Clone the repository:
   git clone https://github.com/oumayma-elghaffouli-ai/projet_agent_quiz.git

2. Navigate to the project directory:
   cd projet_agent_quiz

3. Create a virtual environment:
   python -m venv .venv

4. Activate the environment:
   .\.venv\Scripts\Activate.ps1

5. Install dependencies:
   pip install -r requirements.txt

6. Run the application:
   python app.py

Open http://127.0.0.1:5000 in your browser.

### Project Structure
- pp.py: Flask application and API routes.
- gent_logic.py: AI agent logic and quiz adaptation.
- database.json: Demo learner profile and progress.
- 	emplates/: HTML interfaces.
- equirements.txt: Python dependencies.

### Note
Ollama and the Llama 3 model must be installed and available locally to generate questions. The database.json file contains demo data only.
